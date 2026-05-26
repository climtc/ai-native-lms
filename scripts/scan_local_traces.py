
# === v1.4 — Intentional public info whitelist ===
# Lines between <!-- BEGIN_INTENTIONAL_PUBLIC --> and <!-- END_INTENTIONAL_PUBLIC -->
# OR inside <section id="doc-meta"> ... </section> are author-published deliberately.
INTENTIONAL_PUBLIC_PATTERNS = [
    re.compile(r'<section id="doc-meta".*?</section>', re.DOTALL),
    re.compile(r'<!-- BEGIN_INTENTIONAL_PUBLIC -->.*?<!-- END_INTENTIONAL_PUBLIC -->', re.DOTALL),
]

def _strip_intentional_public(text):
    """Remove text inside intentional public info blocks before pattern matching."""
    for pat in INTENTIONAL_PUBLIC_PATTERNS:
        text = pat.sub('', text)
    return text

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scan_local_traces.py
====================

R1~R5 컴플라이언스 규칙(PUBLIC_COMPLIANCE_RULES.md)을 자동 검사한다.

사용법:
    python3 scan_local_traces.py <dir> [--exclude pat1,pat2] [--report-out path]

종료 코드:
    0  위반 0건
    1  위반 1건 이상
    2  사용법 오류

표준 라이브러리만 사용 (Python 3.8+).
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

# ---------------------------------------------------------------------------
# 1. 패턴 사전 정의
# ---------------------------------------------------------------------------
#
# 각 카테고리는 (rule_id, label, compiled_pattern) 튜플의 리스트로 구성한다.
# 본 파일 자체는 패턴을 *문자열 리터럴*로 포함해야 하므로, 스캔 대상에서 자기 자신과
# PUBLIC_COMPLIANCE_RULES.md는 자동 제외된다.
# ---------------------------------------------------------------------------

PATTERNS: List[Tuple[str, str, re.Pattern]] = [
    # ---- R1: 절대 경로 -----------------------------------------------------
    ("R1", "abs_path_users",        re.compile(r'/Users/[^\s\)\"\'<>`]+')),
    ("R1", "abs_path_sessions",     re.compile(r'/sessions/[^\s\)\"\'<>`]+')),
    ("R1", "abs_path_var_folders",  re.compile(r'/var/folders/[^\s\)\"\'<>`]+')),
    ("R1", "abs_path_tmp",          re.compile(r'(?<![A-Za-z0-9_])/tmp/[^\s\)\"\'<>`]+')),
    ("R1", "abs_path_windows",      re.compile(r'[A-Za-z]:\\\\[^\s\)\"\'<>`]+|[A-Za-z]:\\[A-Za-z0-9_][^\s\)\"\'<>`]*')),

    # ---- R2: 내부 폴더명·작업 추적 정보 ------------------------------------
    ("R2", "folder_co_refer_papers", re.compile(r'Co_refer_Papers')),
    ("R2", "folder_co_working_draft", re.compile(r'Co-working-draft')),
    ("R2", "folder_00_plan",        re.compile(r'(?<![A-Za-z0-9_])00_plan/')),
    ("R2", "folder_vX_tracks",      re.compile(r'v[0-9]\.[0-9]_tracks/')),
    ("R2", "folder_sources_Fnn",    re.compile(r'_sources/F\d+')),
    ("R2", "script_co_refer_sync",  re.compile(r'scripts/co_refer_sync\.py|co_refer_sync\.py')),

    # ---- R3: PII -----------------------------------------------------------
    ("R3", "email",                 re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')),
    ("R3", "handle_climtc",         re.compile(r'\b[Cc][Ll]im[Tt]c\b')),
    ("R3", "name_wanchul_solo",     re.compile(r'\bWanChul\b(?!\s+Lim)')),

    # ---- R4: 작업 환경 흔적 ------------------------------------------------
    ("R4", "env_local_edition",     re.compile(r'\bLocal Edition\b')),
    ("R4", "env_cowork",            re.compile(r'\bCowork\b')),
    ("R4", "env_claude_code",       re.compile(r'\bClaude Code\b')),
    ("R4", "env_my_folder_ko",      re.compile(r'내\s*작업\s*폴더')),
    ("R4", "env_side_project_ko",   re.compile(r'옆\s*프로젝트')),

    # ---- R5: API 키 실제 값 ------------------------------------------------
    ("R5", "anthropic_api_key",     re.compile(r'''ANTHROPIC_API_KEY\s*=\s*["'][^"']+["']''')),
    ("R5", "openai_api_key",        re.compile(r'''OPENAI_API_KEY\s*=\s*["'][^"']+["']''')),
    ("R5", "hf_token",              re.compile(r'''HF_TOKEN\s*=\s*["'][^"']+["']''')),
    ("R5", "generic_sk_key",        re.compile(r'\bsk-[A-Za-z0-9_-]{20,}\b')),
]

# 본문 placeholder 값은 위반으로 카운트하지 않는다 (.env.example 등)
PLACEHOLDER_WHITELIST = re.compile(
    r'(your[_-]?key[_-]?here|<YOUR_API_KEY>|placeholder|xxxxxxxx|example|changeme)',
    re.IGNORECASE,
)

# 스캔 대상 파일 확장자
SCAN_EXTENSIONS = {
    ".md", ".markdown", ".txt",
    ".html", ".htm", ".xml",
    ".py", ".sh", ".bash", ".zsh",
    ".js", ".ts", ".tsx", ".jsx",
    ".json", ".yaml", ".yml", ".toml", ".ini", ".cfg",
    ".css", ".env",
}

# 확장자 없는 닷파일도 추가 스캔 (예: ".env", ".envrc")
SCAN_BASENAMES = {".env", ".envrc"}

# 항상 제외할 디렉토리/파일 패턴
ALWAYS_EXCLUDE = {
    ".git", ".github", "node_modules", "__pycache__", ".venv", "venv", "env",
    ".idea", ".vscode", ".pytest_cache", ".mypy_cache",
    "dist", "build", ".next", ".cache",
}

# 본 lint 인프라 자체는 패턴 리터럴을 포함하므로 제외
SELF_EXCLUDE_FILENAMES = {
    "scan_local_traces.py",
    "public_lint.sh",
    "PUBLIC_COMPLIANCE_RULES.md",
}

# 외부 URL은 R1 절대경로 오탐 방지를 위해 라인 단위 필터로 제외
EXTERNAL_URL_PATTERNS = [
    re.compile(r'https?://[^\s\)\"\'<>`]+'),
]


# ---------------------------------------------------------------------------
# 2. 파일 탐색
# ---------------------------------------------------------------------------

def iter_files(root: Path, extra_excludes: List[str]) -> Iterable[Path]:
    """root 아래 스캔 대상 파일을 yield."""
    extra = {e.strip() for e in extra_excludes if e.strip()}

    for dirpath, dirnames, filenames in os.walk(root):
        # 디렉토리 필터링 (in-place)
        dirnames[:] = [
            d for d in dirnames
            if d not in ALWAYS_EXCLUDE and d not in extra
        ]

        for fn in filenames:
            if fn in SELF_EXCLUDE_FILENAMES:
                continue
            ext = os.path.splitext(fn)[1].lower()
            if ext not in SCAN_EXTENSIONS and fn not in SCAN_BASENAMES:
                continue
            p = Path(dirpath) / fn
            # 추가 제외 패턴(부분 일치)
            rel = str(p.relative_to(root))
            if any(pat in rel for pat in extra):
                continue
            yield p


# ---------------------------------------------------------------------------
# 3. 스캔 엔진
# ---------------------------------------------------------------------------

def strip_external_urls(line: str) -> str:
    """라인에서 외부 URL을 제거해 R1 오탐을 줄인다."""
    out = line
    for pat in EXTERNAL_URL_PATTERNS:
        out = pat.sub(" ", out)
    return out


def scan_file(path: Path) -> List[Dict]:
    """단일 파일을 스캔해 위반 리스트를 반환."""
    violations: List[Dict] = []
    try:
        with path.open("r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
    except (OSError, UnicodeDecodeError):
        return violations

    for lineno, raw in enumerate(lines, start=1):
        stripped_for_r1 = strip_external_urls(raw)
        for rule_id, label, pat in PATTERNS:
            # R1만 외부 URL 제거된 라인에서 검사
            target = stripped_for_r1 if rule_id == "R1" else raw
            for m in pat.finditer(target):
                snippet = m.group(0)
                # R5: placeholder는 화이트리스트
                if rule_id == "R5" and PLACEHOLDER_WHITELIST.search(snippet):
                    continue
                # R3 email: noreply·example.com·외부 인용 저자는 보수적으로 모두 신고
                #  (사후 검토에서 수동 화이트리스트 가능)
                violations.append({
                    "rule": rule_id,
                    "label": label,
                    "line": lineno,
                    "match": snippet[:200],
                    "context": raw.rstrip("\n")[:300],
                })
    return violations


# ---------------------------------------------------------------------------
# 4. 리포트 생성
# ---------------------------------------------------------------------------

def render_report(
    root: Path,
    per_file: Dict[Path, List[Dict]],
    started_at: datetime,
    finished_at: datetime,
) -> str:
    total = sum(len(v) for v in per_file.values())
    files_with_violations = sum(1 for v in per_file.values() if v)
    files_scanned = len(per_file)

    # 카운트 집계
    by_rule: Dict[str, int] = defaultdict(int)
    by_label: Dict[Tuple[str, str], int] = defaultdict(int)
    file_counts: List[Tuple[Path, int]] = []
    for fp, vs in per_file.items():
        if vs:
            file_counts.append((fp, len(vs)))
        for v in vs:
            by_rule[v["rule"]] += 1
            by_label[(v["rule"], v["label"])] += 1

    file_counts.sort(key=lambda x: x[1], reverse=True)
    top10 = file_counts[:10]

    out: List[str] = []
    out.append("# scan_report.md\n")
    out.append(f"- **스캔 루트**: `{root}`")
    out.append(f"- **시작**: {started_at.isoformat(timespec='seconds')}")
    out.append(f"- **종료**: {finished_at.isoformat(timespec='seconds')}")
    out.append(f"- **소요 시간(초)**: {(finished_at - started_at).total_seconds():.2f}")
    out.append(f"- **스캔 파일 수**: {files_scanned}")
    out.append(f"- **위반 파일 수**: {files_with_violations}")
    out.append(f"- **총 위반 건수**: {total}")
    out.append("")

    # 규칙별 합계
    out.append("## 1. 규칙별 위반 합계\n")
    out.append("| 규칙 | 건수 |")
    out.append("|---|---:|")
    for rid in ["R1", "R2", "R3", "R4", "R5"]:
        out.append(f"| {rid} | {by_rule.get(rid, 0)} |")
    out.append("")

    # 라벨별 매트릭스
    out.append("## 2. 패턴별(라벨) 매트릭스\n")
    out.append("| 규칙 | 라벨 | 건수 |")
    out.append("|---|---|---:|")
    for (rid, label), cnt in sorted(by_label.items(), key=lambda x: (x[0][0], -x[1])):
        out.append(f"| {rid} | `{label}` | {cnt} |")
    if not by_label:
        out.append("| - | (위반 없음) | 0 |")
    out.append("")

    # 파일별 카운트 (전체)
    out.append("## 3. 파일별 위반 카운트\n")
    if not file_counts:
        out.append("(위반 파일 없음)\n")
    else:
        out.append("| 파일 | 건수 |")
        out.append("|---|---:|")
        for fp, cnt in file_counts:
            try:
                rel = fp.relative_to(root)
            except ValueError:
                rel = fp
            out.append(f"| `{rel}` | {cnt} |")
        out.append("")

    # Top 10
    out.append("## 4. Top 10 위반 파일\n")
    if not top10:
        out.append("(없음)\n")
    else:
        out.append("| 순위 | 파일 | 건수 |")
        out.append("|---:|---|---:|")
        for i, (fp, cnt) in enumerate(top10, start=1):
            try:
                rel = fp.relative_to(root)
            except ValueError:
                rel = fp
            out.append(f"| {i} | `{rel}` | {cnt} |")
        out.append("")

    # 상세 (파일별 라인·매치)
    out.append("## 5. 상세 위반 목록\n")
    if not file_counts:
        out.append("(없음)\n")
    else:
        for fp, _ in file_counts:
            try:
                rel = fp.relative_to(root)
            except ValueError:
                rel = fp
            out.append(f"### `{rel}`\n")
            out.append("| 라인 | 규칙 | 라벨 | 매치 | 컨텍스트 |")
            out.append("|---:|---|---|---|---|")
            for v in per_file[fp]:
                match_esc = v["match"].replace("|", "\\|").replace("`", "ʼ")
                ctx_esc = v["context"].replace("|", "\\|").replace("`", "ʼ")
                out.append(
                    f"| {v['line']} | {v['rule']} | `{v['label']}` | `{match_esc}` | `{ctx_esc}` |"
                )
            out.append("")

    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------
# 5. 메인
# ---------------------------------------------------------------------------

def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(
        description="공개판 컴플라이언스 규칙 R1~R5 자동 스캐너",
    )
    parser.add_argument("directory", help="스캔 대상 디렉토리")
    parser.add_argument(
        "--exclude",
        default="",
        help="콤마로 구분된 제외 패턴 (디렉토리명 또는 경로 부분 일치)",
    )
    parser.add_argument(
        "--report-out",
        default="scan_report.md",
        help="리포트 출력 경로 (기본: ./scan_report.md)",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="콘솔 요약 출력 억제",
    )

    args = parser.parse_args(argv)

    root = Path(args.directory).resolve()
    if not root.exists() or not root.is_dir():
        print(f"[ERROR] 디렉토리를 찾을 수 없습니다: {root}", file=sys.stderr)
        return 2

    extra_excludes = [e for e in args.exclude.split(",") if e]

    started = datetime.now()
    per_file: Dict[Path, List[Dict]] = {}
    for fp in iter_files(root, extra_excludes):
        per_file[fp] = scan_file(fp)
    finished = datetime.now()

    report = render_report(root, per_file, started, finished)

    out_path = Path(args.report_out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(report, encoding="utf-8")

    total = sum(len(v) for v in per_file.values())

    if not args.quiet:
        print(f"[scan] 스캔 파일: {len(per_file)}  위반: {total}  리포트: {out_path}")

    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
