#!/usr/bin/env bash
# =============================================================================
# public_lint.sh
# -----------------------------------------------------------------------------
# v1.3 Public Edition을 위한 통합 lint 스크립트.
# scan_local_traces.py 위에 다음 추가 검사를 얹는다:
#   (1) 외부 링크 broken 체크 (curl -I HEAD, --no-link-check로 비활성 가능)
#   (2) HTML 앵커 일관성 (href="#xxx"에 대응하는 id="xxx" 존재 확인)
#   (3) 시뮬레이션 활성화 코드 검사 (if (true), DEBUG=true 등)
#
# 사용법:
#   bash public_lint.sh <dir> [--no-link-check] [--report-out path]
#
# 종료 코드:
#   0  모든 검사 통과
#   1  하나 이상 실패
#   2  사용법 오류
#
# 호환: macOS Bash 3.2+, Linux Bash 4+, zsh
# 의존: python3, awk, sed, grep. curl은 선택(외부 링크 체크용).
# =============================================================================

set -u
# pipefail은 일부 zsh 빌트인에서 동작이 다르므로 명시적으로만 사용

# ---------------------------------------------------------------------------
# 0. 인자 파싱
# ---------------------------------------------------------------------------
TARGET_DIR=""
LINT_REPORT="lint_report.md"
DO_LINK_CHECK=1

while [ $# -gt 0 ]; do
  case "$1" in
    --no-link-check)
      DO_LINK_CHECK=0
      shift
      ;;
    --report-out)
      LINT_REPORT="$2"
      shift 2
      ;;
    -h|--help)
      sed -n '1,30p' "$0"
      exit 0
      ;;
    *)
      if [ -z "$TARGET_DIR" ]; then
        TARGET_DIR="$1"
        shift
      else
        echo "[ERROR] 알 수 없는 인자: $1" >&2
        exit 2
      fi
      ;;
  esac
done

if [ -z "$TARGET_DIR" ]; then
  echo "사용법: bash public_lint.sh <dir> [--no-link-check] [--report-out path]" >&2
  exit 2
fi

if [ ! -d "$TARGET_DIR" ]; then
  echo "[ERROR] 디렉토리를 찾을 수 없습니다: $TARGET_DIR" >&2
  exit 2
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SCAN_PY="$SCRIPT_DIR/scan_local_traces.py"

if [ ! -f "$SCAN_PY" ]; then
  echo "[ERROR] scan_local_traces.py를 같은 디렉토리에서 찾을 수 없습니다: $SCAN_PY" >&2
  exit 2
fi

# 절대 경로로 변환
TARGET_DIR="$(cd "$TARGET_DIR" && pwd)"
LINT_REPORT_ABS="$(cd "$(dirname "$LINT_REPORT")" 2>/dev/null && pwd)/$(basename "$LINT_REPORT")"
if [ -z "$LINT_REPORT_ABS" ] || [ "$LINT_REPORT_ABS" = "/$(basename "$LINT_REPORT")" ]; then
  LINT_REPORT_ABS="$(pwd)/$(basename "$LINT_REPORT")"
fi

TMPDIR_LINT="$(mktemp -d 2>/dev/null || mktemp -d -t public_lint)"
trap 'rm -rf "$TMPDIR_LINT"' EXIT

SCAN_REPORT="$TMPDIR_LINT/scan_report.md"
LINK_REPORT="$TMPDIR_LINT/links.txt"
ANCHOR_REPORT="$TMPDIR_LINT/anchors.txt"
SIM_REPORT="$TMPDIR_LINT/simulation.txt"

START_TS="$(date "+%Y-%m-%dT%H:%M:%S")"

# 검사별 결과 코드 (0=pass, 1=fail)
RES_SCAN=0
RES_LINK=0
RES_ANCHOR=0
RES_SIM=0

CNT_SCAN=0
CNT_LINK_BROKEN=0
CNT_LINK_CHECKED=0
CNT_ANCHOR_MISSING=0
CNT_ANCHOR_CHECKED=0
CNT_SIM=0

# ---------------------------------------------------------------------------
# 1. scan_local_traces.py 실행
# ---------------------------------------------------------------------------
echo "[1/4] scan_local_traces.py 실행..."
python3 "$SCAN_PY" "$TARGET_DIR" --report-out "$SCAN_REPORT" --quiet
RES_SCAN=$?
if [ -f "$SCAN_REPORT" ]; then
  CNT_SCAN=$(awk -F': ' '/총 위반 건수/ {gsub(/\*/,"",$2); print $2+0; exit}' "$SCAN_REPORT")
  [ -z "$CNT_SCAN" ] && CNT_SCAN=0
fi

# ---------------------------------------------------------------------------
# 2. HTML 앵커 일관성 검사
# ---------------------------------------------------------------------------
echo "[2/4] HTML 앵커 일관성 검사..."
: > "$ANCHOR_REPORT"

# find로 HTML 파일 수집 (null-separated로 공백 안전)
while IFS= read -r -d '' html_file; do
  # href="#anchor" 추출
  hrefs=$(grep -oE 'href="#[^"]+"' "$html_file" 2>/dev/null \
            | sed -E 's/href="#([^"]+)"/\1/' | sort -u)
  # id="anchor" 추출 (a name=도 함께)
  ids=$( { grep -oE 'id="[^"]+"' "$html_file" 2>/dev/null | sed -E 's/id="([^"]+)"/\1/';
           grep -oE 'name="[^"]+"' "$html_file" 2>/dev/null | sed -E 's/name="([^"]+)"/\1/'; } \
         | sort -u)

  if [ -z "$hrefs" ]; then
    continue
  fi

  while IFS= read -r anchor; do
    [ -z "$anchor" ] && continue
    CNT_ANCHOR_CHECKED=$((CNT_ANCHOR_CHECKED + 1))
    if ! printf "%s\n" "$ids" | grep -qx "$anchor"; then
      CNT_ANCHOR_MISSING=$((CNT_ANCHOR_MISSING + 1))
      echo "$html_file :: #$anchor" >> "$ANCHOR_REPORT"
    fi
  done <<EOF
$hrefs
EOF
done < <(find "$TARGET_DIR" -type f \( -name '*.html' -o -name '*.htm' \) -print0)

if [ "$CNT_ANCHOR_MISSING" -gt 0 ]; then
  RES_ANCHOR=1
fi

# ---------------------------------------------------------------------------
# 3. 시뮬레이션 활성화 코드 검사
# ---------------------------------------------------------------------------
echo "[3/4] 시뮬레이션 활성화 코드 검사..."
: > "$SIM_REPORT"

# 패턴:
#  - if ( true ) { ... }
#  - if (true) ...
#  - const DEMO_MODE = true
#  - SIMULATION = true
#  - DEBUG = true   (값이 true인 명시 할당만)
# 본 lint 인프라 자체와 PUBLIC_COMPLIANCE_RULES.md는 제외.
SIM_PATTERN='if[[:space:]]*\([[:space:]]*true[[:space:]]*\)|(DEMO_MODE|SIMULATION|DEBUG|FAKE|MOCK)[[:space:]]*=[[:space:]]*true|//[[:space:]]*TODO[[:space:]]*:.*(simulate|simulation|mock)'

while IFS= read -r -d '' f; do
  base="$(basename "$f")"
  case "$base" in
    public_lint.sh|scan_local_traces.py|PUBLIC_COMPLIANCE_RULES.md|lint_report.md|scan_report.md)
      continue
      ;;
  esac
  matches=$(grep -nE "$SIM_PATTERN" "$f" 2>/dev/null || true)
  if [ -n "$matches" ]; then
    while IFS= read -r line; do
      [ -z "$line" ] && continue
      echo "$f :: $line" >> "$SIM_REPORT"
      CNT_SIM=$((CNT_SIM + 1))
    done <<EOF
$matches
EOF
  fi
done < <(find "$TARGET_DIR" -type f \( \
    -name '*.html' -o -name '*.htm' -o -name '*.js' -o -name '*.ts' \
    -o -name '*.tsx' -o -name '*.jsx' -o -name '*.py' -o -name '*.sh' \
  \) -print0)

if [ "$CNT_SIM" -gt 0 ]; then
  RES_SIM=1
fi

# ---------------------------------------------------------------------------
# 4. 외부 링크 broken 체크 (선택)
# ---------------------------------------------------------------------------
echo "[4/4] 외부 링크 broken 체크..."
: > "$LINK_REPORT"

if [ "$DO_LINK_CHECK" -eq 0 ]; then
  echo "(skipped: --no-link-check)" > "$LINK_REPORT"
elif ! command -v curl >/dev/null 2>&1; then
  echo "(skipped: curl not found)" > "$LINK_REPORT"
else
  # 모든 텍스트성 파일에서 http(s) URL 수집
  urls_file="$TMPDIR_LINT/urls.txt"
  : > "$urls_file"

  while IFS= read -r -d '' f; do
    grep -oE 'https?://[^[:space:]\)\"'"'"'<>`]+' "$f" 2>/dev/null \
      | sed -E 's/[\.,;:\)\]]+$//' >> "$urls_file"
  done < <(find "$TARGET_DIR" -type f \( \
      -name '*.html' -o -name '*.htm' -o -name '*.md' \
      -o -name '*.txt' -o -name '*.json' -o -name '*.yaml' -o -name '*.yml' \
    \) -print0)

  # 중복 제거
  sort -u "$urls_file" -o "$urls_file"

  while IFS= read -r url; do
    [ -z "$url" ] && continue
    CNT_LINK_CHECKED=$((CNT_LINK_CHECKED + 1))
    # HEAD 요청, 타임아웃 5s, 리다이렉트 따라감
    code=$(curl -s -o /dev/null -w "%{http_code}" -I -L --max-time 5 "$url" 2>/dev/null || echo "000")
    case "$code" in
      2*|3*)
        : # OK
        ;;
      *)
        CNT_LINK_BROKEN=$((CNT_LINK_BROKEN + 1))
        echo "$code :: $url" >> "$LINK_REPORT"
        ;;
    esac
  done < "$urls_file"

  if [ "$CNT_LINK_BROKEN" -gt 0 ]; then
    RES_LINK=1
  fi
fi

END_TS="$(date "+%Y-%m-%dT%H:%M:%S")"

# ---------------------------------------------------------------------------
# 5. 리포트 작성
# ---------------------------------------------------------------------------
{
  echo "# lint_report.md"
  echo ""
  echo "- **대상 디렉토리**: \`$TARGET_DIR\`"
  echo "- **시작**: $START_TS"
  echo "- **종료**: $END_TS"
  echo ""
  echo "## 1. 검사 요약"
  echo ""
  echo "| # | 검사 항목 | 결과 | 건수 |"
  echo "|---:|---|:---:|---:|"
  if [ "$RES_SCAN" -eq 0 ]; then S1="PASS"; else S1="FAIL"; fi
  if [ "$RES_ANCHOR" -eq 0 ]; then S2="PASS"; else S2="FAIL"; fi
  if [ "$RES_SIM" -eq 0 ]; then S3="PASS"; else S3="FAIL"; fi
  if [ "$DO_LINK_CHECK" -eq 0 ]; then
    S4="SKIP"
  elif [ "$RES_LINK" -eq 0 ]; then
    S4="PASS"
  else
    S4="FAIL"
  fi
  echo "| 1 | scan_local_traces.py (R1-R5) | $S1 | $CNT_SCAN |"
  echo "| 2 | HTML 앵커 일관성 | $S2 | 누락 $CNT_ANCHOR_MISSING / 점검 $CNT_ANCHOR_CHECKED |"
  echo "| 3 | 시뮬레이션 활성화 코드 | $S3 | $CNT_SIM |"
  echo "| 4 | 외부 링크 broken | $S4 | broken $CNT_LINK_BROKEN / 점검 $CNT_LINK_CHECKED |"
  echo ""

  echo "## 2. R1-R5 스캔 결과"
  echo ""
  if [ -f "$SCAN_REPORT" ]; then
    cat "$SCAN_REPORT"
  else
    echo "(scan_report.md 생성 실패)"
  fi
  echo ""

  echo "## 3. HTML 앵커 누락"
  echo ""
  if [ -s "$ANCHOR_REPORT" ]; then
    echo '```'
    cat "$ANCHOR_REPORT"
    echo '```'
  else
    echo "(누락 없음)"
  fi
  echo ""

  echo "## 4. 시뮬레이션 활성화 코드"
  echo ""
  if [ -s "$SIM_REPORT" ]; then
    echo '```'
    cat "$SIM_REPORT"
    echo '```'
  else
    echo "(발견 없음)"
  fi
  echo ""

  echo "## 5. 외부 링크 broken"
  echo ""
  if [ -s "$LINK_REPORT" ]; then
    echo '```'
    cat "$LINK_REPORT"
    echo '```'
  else
    echo "(broken 없음)"
  fi
  echo ""
} > "$LINT_REPORT_ABS"

echo ""
echo "==============================================================="
echo "  scan_local_traces (R1-R5)     : $S1  (위반 $CNT_SCAN)"
echo "  HTML 앵커 일관성              : $S2  (누락 $CNT_ANCHOR_MISSING / 점검 $CNT_ANCHOR_CHECKED)"
echo "  시뮬레이션 활성화 코드        : $S3  ($CNT_SIM)"
echo "  외부 링크 broken              : $S4  (broken $CNT_LINK_BROKEN / 점검 $CNT_LINK_CHECKED)"
echo "  리포트                        : $LINT_REPORT_ABS"
echo "==============================================================="

# 최종 종료 코드
if [ "$RES_SCAN" -ne 0 ] || [ "$RES_ANCHOR" -ne 0 ] || [ "$RES_SIM" -ne 0 ] || [ "$RES_LINK" -ne 0 ]; then
  exit 1
fi
exit 0
