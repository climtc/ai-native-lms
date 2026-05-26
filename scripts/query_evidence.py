#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
query_evidence.py
=================

docs/evidence/*.md 의 문헌 메타데이터를 인메모리 인덱스로 적재하고,
컴포넌트·표준·키워드·가설별로 evidence 를 조회하는 CLI.

원본 파일은 사람이 읽는 마크다운이므로, 본 스크립트는 다음 패턴을 파싱한다:
  - 헤더 (`#`, `##`, `###`) — 주제·영역·하위 카테고리
  - 표 행 (`| 저자/제목 | 연도 | 등급 | URL |`)
  - URL 패턴 (`https?://...`)
  - 등급 패턴 (`A`, `B`, `C`)
  - 연도 패턴 (4 자리)

가설 조회는 docs/patches/traceability_matrix.json (F-001~F-100 × H1~H7) 을 사용한다.

표준 라이브러리만 사용 (Python 3.8+).

사용 예시:
    python3 scripts/query_evidence.py --list
    python3 scripts/query_evidence.py --component learning_activity_registry
    python3 scripts/query_evidence.py --standard "xAPI"
    python3 scripts/query_evidence.py --keyword "scaffolding"
    python3 scripts/query_evidence.py --hypothesis H4
    python3 scripts/query_evidence.py --topic national_policy
    python3 scripts/query_evidence.py --year 2025 --grade A

종료 코드:
    0  결과 1 건 이상
    1  결과 0 건
    2  사용법 오류
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set, Tuple

# ---------------------------------------------------------------------------
# 0. 기본 경로 (docs/ 디렉토리 기준 상대)
# ---------------------------------------------------------------------------

THIS_FILE = Path(__file__).resolve()
PROJECT_ROOT = THIS_FILE.parent.parent
EVIDENCE_DIR = PROJECT_ROOT / "docs" / "evidence"
PATCHES_DIR = PROJECT_ROOT / "docs" / "patches"
TRACEABILITY_JSON = PATCHES_DIR / "traceability_matrix.json"


# ---------------------------------------------------------------------------
# 1. 데이터 모델
# ---------------------------------------------------------------------------

@dataclass
class EvidenceRecord:
    """단일 문헌 evidence 레코드."""
    topic: str                  # 파일명(확장자 제외)
    section: str                # 직속 헤더 텍스트
    title: str                  # 문헌 제목
    year: Optional[str] = None
    grade: Optional[str] = None  # A | B | C
    url: Optional[str] = None
    raw_line: str = ""          # 원본 표 행 또는 항목 텍스트

    def matches_keyword(self, kw: str) -> bool:
        needle = kw.lower()
        haystack = " ".join(filter(None, [
            self.topic, self.section, self.title, self.raw_line
        ])).lower()
        return needle in haystack


# ---------------------------------------------------------------------------
# 2. 파서
# ---------------------------------------------------------------------------

# 표 행 패턴: "| 셀1 | 셀2 | 셀3 | 셀4 |" (구분선 |---|---| 행은 제외)
ROW_PAT = re.compile(r"^\|(.+)\|\s*$")
DIVIDER_PAT = re.compile(r"^\|[\s\-:|]+\|\s*$")
HEADER_PAT = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
URL_PAT = re.compile(r"https?://[^\s\)\"'<>`]+")
YEAR_PAT = re.compile(r"\b(19\d{2}|20\d{2})\b")
GRADE_PAT = re.compile(r"\b([ABC])\b(?:\s*/\s*\d+)?")

# 표 헤더 키 후보 (다양한 표 스키마 흡수)
HEADER_KEYS_TITLE = {"출처", "문헌", "서지", "title"}
HEADER_KEYS_YEAR = {"연도", "year"}
HEADER_KEYS_GRADE = {"등급", "grade"}
HEADER_KEYS_URL = {"url", "링크", "link"}


def _split_row(row_inner: str) -> List[str]:
    """파이프 표 내부 셀 리스트."""
    return [c.strip() for c in row_inner.split("|")]


def _identify_header(cells: List[str]) -> Optional[Dict[str, int]]:
    """표 헤더라면 컬럼 인덱스 매핑을 반환, 아니면 None."""
    low = [c.lower() for c in cells]
    mapping: Dict[str, int] = {}
    for i, c in enumerate(low):
        if c in HEADER_KEYS_TITLE:
            mapping["title"] = i
        elif c in HEADER_KEYS_YEAR:
            mapping["year"] = i
        elif c in HEADER_KEYS_GRADE:
            mapping["grade"] = i
        elif c in HEADER_KEYS_URL:
            mapping["url"] = i
    if "title" in mapping:
        return mapping
    return None


def _parse_md(path: Path) -> List[EvidenceRecord]:
    """단일 마크다운 파일에서 EvidenceRecord 목록을 추출."""
    topic = path.stem
    records: List[EvidenceRecord] = []
    if not path.exists():
        return records

    current_section = ""
    table_header_map: Optional[Dict[str, int]] = None

    text = path.read_text(encoding="utf-8")
    for raw_line in text.splitlines():
        # 헤더
        m_hdr = HEADER_PAT.match(raw_line)
        if m_hdr:
            current_section = m_hdr.group(2).strip()
            table_header_map = None   # 헤더 바뀌면 표 컨텍스트 초기화
            continue

        # 표 구분선
        if DIVIDER_PAT.match(raw_line):
            continue

        # 표 행
        m_row = ROW_PAT.match(raw_line)
        if m_row:
            cells = _split_row(m_row.group(1))
            cells = [c for c in cells if c is not None]
            # 헤더 행 감지
            mapping = _identify_header(cells)
            if mapping is not None:
                table_header_map = mapping
                continue
            if table_header_map is None:
                continue
            # 데이터 행 처리
            try:
                title = cells[table_header_map["title"]]
            except (KeyError, IndexError):
                continue
            year = None
            grade = None
            url = None
            if "year" in table_header_map and table_header_map["year"] < len(cells):
                m_y = YEAR_PAT.search(cells[table_header_map["year"]])
                if m_y:
                    year = m_y.group(1)
            if "grade" in table_header_map and table_header_map["grade"] < len(cells):
                m_g = GRADE_PAT.search(cells[table_header_map["grade"]])
                if m_g:
                    grade = m_g.group(1)
            if "url" in table_header_map and table_header_map["url"] < len(cells):
                m_u = URL_PAT.search(cells[table_header_map["url"]])
                if m_u:
                    url = m_u.group(0)
            # 표 셀에 URL 이 없으면 같은 행 어디서든 첫 URL 검출
            if url is None:
                m_u = URL_PAT.search(raw_line)
                if m_u:
                    url = m_u.group(0)
            # 제목이 ID 마커("**KPI-..."), 단순 합계행 등이면 스킵
            if not title or title.startswith("|") or title == "—":
                continue
            records.append(EvidenceRecord(
                topic=topic, section=current_section,
                title=title, year=year, grade=grade, url=url,
                raw_line=raw_line.strip(),
            ))
            continue

        # 표 외부의 단순 항목: "- *Title* (Year)" 같은 형식
        if raw_line.lstrip().startswith(("- ", "* ")):
            line_body = raw_line.lstrip()[2:].strip()
            m_u = URL_PAT.search(line_body)
            m_y = YEAR_PAT.search(line_body)
            if m_u or m_y:
                title = re.sub(r"\(.*?\)$", "", line_body).strip()
                title = re.sub(r"http\S+$", "", title).strip(" .-")
                records.append(EvidenceRecord(
                    topic=topic, section=current_section,
                    title=title or line_body,
                    year=m_y.group(1) if m_y else None,
                    url=m_u.group(0) if m_u else None,
                    raw_line=line_body,
                ))
    return records


def load_index(evidence_dir: Path = EVIDENCE_DIR) -> List[EvidenceRecord]:
    """docs/evidence/ 의 모든 .md 파일을 적재한다."""
    out: List[EvidenceRecord] = []
    if not evidence_dir.exists():
        return out
    for path in sorted(evidence_dir.glob("*.md")):
        out.extend(_parse_md(path))
    return out


# ---------------------------------------------------------------------------
# 3. traceability_matrix.json 조회
# ---------------------------------------------------------------------------

def load_traceability(path: Path = TRACEABILITY_JSON) -> Dict[str, Dict[str, int]]:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def features_for_hypothesis(matrix: Dict[str, Dict[str, int]],
                            hypothesis: str,
                            min_strength: int = 1) -> List[Tuple[str, int]]:
    """가설 ID(H1~H7)에 대해 매핑된 (기능ID, 강도) 목록."""
    out: List[Tuple[str, int]] = []
    for fid, hmap in matrix.items():
        v = hmap.get(hypothesis, 0)
        if v >= min_strength:
            out.append((fid, v))
    out.sort(key=lambda x: (-x[1], x[0]))
    return out


# ---------------------------------------------------------------------------
# 4. 필터
# ---------------------------------------------------------------------------

def filter_records(records: List[EvidenceRecord],
                   topic: Optional[str] = None,
                   component: Optional[str] = None,
                   standard: Optional[str] = None,
                   keyword: Optional[str] = None,
                   year: Optional[str] = None,
                   grade: Optional[str] = None) -> List[EvidenceRecord]:
    out: List[EvidenceRecord] = []
    for r in records:
        if topic and r.topic != topic:
            continue
        if component and not r.matches_keyword(component):
            continue
        if standard and not r.matches_keyword(standard):
            continue
        if keyword and not r.matches_keyword(keyword):
            continue
        if year and (r.year or "") != year:
            continue
        if grade and (r.grade or "") != grade.upper():
            continue
        out.append(r)
    return out


# ---------------------------------------------------------------------------
# 5. 출력
# ---------------------------------------------------------------------------

def fmt_record(r: EvidenceRecord) -> str:
    bits = []
    if r.grade:
        bits.append(f"[{r.grade}]")
    if r.year:
        bits.append(r.year)
    bits.append(r.title)
    line = " ".join(bits)
    if r.url:
        line += f"\n    {r.url}"
    line += f"\n    topic={r.topic} :: {r.section}"
    return line


def print_records(records: List[EvidenceRecord]) -> None:
    if not records:
        print("(결과 없음)")
        return
    for i, r in enumerate(records, 1):
        print(f"{i:>3}. {fmt_record(r)}")
    print()
    print(f"총 {len(records)} 건")


def print_topics(records: List[EvidenceRecord]) -> None:
    by_topic: Dict[str, int] = {}
    for r in records:
        by_topic[r.topic] = by_topic.get(r.topic, 0) + 1
    print("docs/evidence/ 인덱스")
    print("-" * 60)
    for topic, n in sorted(by_topic.items()):
        print(f"  {topic:35s}  {n:>4} 건")
    print("-" * 60)
    print(f"  {'TOTAL':35s}  {sum(by_topic.values()):>4} 건")


# ---------------------------------------------------------------------------
# 6. CLI
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="query_evidence.py",
        description="docs/evidence/ 의 문헌 evidence 조회 CLI",
    )
    p.add_argument("--list", action="store_true",
                   help="전체 문헌 인덱스를 주제별 건수와 함께 출력")
    p.add_argument("--topic",
                   help="특정 주제 파일명 (예: national_policy, agent_taxonomy)")
    p.add_argument("--component",
                   help="컴포넌트 키워드 (예: learning_activity_registry)")
    p.add_argument("--standard",
                   help="표준 키워드 (예: xAPI, Caliper, OneRoster, Edu-API, CASE)")
    p.add_argument("--keyword",
                   help="자유 키워드 (제목/섹션/원본 행 어디서든 부분 일치)")
    p.add_argument("--hypothesis",
                   help="가설 ID (H1~H7). traceability_matrix.json 기반 기능 매핑")
    p.add_argument("--min-strength", type=int, default=1,
                   help="--hypothesis 사용 시 evidence 강도 임계 (기본 1)")
    p.add_argument("--year",
                   help="연도 필터 (예: 2025)")
    p.add_argument("--grade", choices=["A", "B", "C", "a", "b", "c"],
                   help="등급 필터")
    p.add_argument("--evidence-dir", default=str(EVIDENCE_DIR),
                   help="evidence 디렉토리 경로(기본: docs/evidence)")
    p.add_argument("--json", action="store_true",
                   help="JSON 으로 출력")
    return p


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)

    evidence_dir = Path(args.evidence_dir)
    records = load_index(evidence_dir)

    # --hypothesis 단독: 기능 매핑 출력
    if args.hypothesis and not any([args.topic, args.component, args.standard,
                                     args.keyword, args.year, args.grade]):
        matrix = load_traceability()
        if not matrix:
            print("traceability_matrix.json 을 찾을 수 없거나 비어 있습니다.",
                  file=sys.stderr)
            return 1
        h = args.hypothesis.upper()
        feats = features_for_hypothesis(matrix, h, min_strength=args.min_strength)
        if args.json:
            print(json.dumps([{"feature": f, "strength": s} for f, s in feats],
                             ensure_ascii=False, indent=2))
        else:
            if not feats:
                print(f"(가설 {h} 에 매핑된 기능 없음)")
                return 1
            for f, s in feats:
                print(f"  {f:8s}  강도={s}")
            print()
            print(f"총 {len(feats)} 기능")
        return 0 if feats else 1

    # --list
    if args.list:
        print_topics(records)
        return 0 if records else 1

    # 필터
    out = filter_records(
        records,
        topic=args.topic,
        component=args.component,
        standard=args.standard,
        keyword=args.keyword,
        year=args.year,
        grade=args.grade,
    )

    if args.json:
        payload = [{
            "topic": r.topic, "section": r.section, "title": r.title,
            "year": r.year, "grade": r.grade, "url": r.url,
        } for r in out]
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print_records(out)

    return 0 if out else 1


if __name__ == "__main__":
    sys.exit(main())
