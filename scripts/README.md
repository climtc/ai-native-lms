# scripts/

본 디렉토리는 AI-Native LMS 보고서 v1.3 Public Edition의 *외부 공개용 유틸리티 스크립트*를 모은다.

## 파일

| 파일 | 설명 | 의존 |
|------|------|------|
| `query_evidence.py` | `docs/evidence/*.md` 의 문헌 메타데이터를 읽어 컴포넌트·표준·키워드·가설별 evidence 를 조회하는 CLI | Python 3.8+ 표준 라이브러리만 |
| `public_lint.sh` | 보고서 공개 디렉토리에 대해 R1~R5 컴플라이언스, HTML 앵커 일관성, 시뮬레이션 활성화 코드, 외부 링크 broken 점검을 수행하는 통합 lint | bash, python3, awk, sed, grep, curl(선택) |
| `scan_local_traces.py` | R1~R5 컴플라이언스 규칙(절대 경로·내부 폴더명·이메일·API 키 패턴 등) 자동 스캐너 | Python 3.8+ 표준 라이브러리만 |

## 사용법

### evidence 조회

```bash
# 특정 컴포넌트에 매핑된 문헌
python3 scripts/query_evidence.py --component learning_activity_registry

# 특정 표준 키워드
python3 scripts/query_evidence.py --standard "xAPI"
python3 scripts/query_evidence.py --standard "Caliper"

# 자유 키워드
python3 scripts/query_evidence.py --keyword "scaffolding"

# 가설별(traceability_matrix.json 기반)
python3 scripts/query_evidence.py --hypothesis H4

# 전체 문헌 인덱스 출력
python3 scripts/query_evidence.py --list
```

### Lint

```bash
# 보고서 디렉토리 전체 lint
bash scripts/public_lint.sh report --report-out lint_report.md

# 외부 링크 체크 생략 (오프라인 환경)
bash scripts/public_lint.sh report --no-link-check
```

### 컴플라이언스 스캔만

```bash
python3 scripts/scan_local_traces.py report --report-out scan_report.md
```

## R 규칙 약칭

- **R1** — 사용자 홈, 세션 마운트, Windows 드라이브 등 *절대 경로* 노출 금지
- **R2** — 내부 작업 폴더명(예: 워킹 폴더, 참고문헌 폴더, 트랙 폴더) 노출 금지
- **R3** — 사용자 이메일·실명 노출 금지
- **R4** — 작업 추적 정보(트랙 번호, 에이전트 ID, 세션 ID) 노출 금지
- **R5** — API 키·시크릿 토큰 노출 금지

상세 규칙 정의는 보고서 컴플라이언스 문서를 참조한다.
