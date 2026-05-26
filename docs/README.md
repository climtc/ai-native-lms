# docs/

본 디렉토리는 AI-Native LMS 보고서 v1.3 Public Edition의 *외부 공개용 보조 자료*를 모은다. 보고서 본문(`report/`)에서 "(문헌 분석 자료)", "(컴포넌트 ↔ 문헌 매핑 자료)" 등으로 일반화된 인용은 모두 이 디렉토리 안 파일을 가리킨다.

## 디렉토리 구조

```
docs/
├── README.md                            # 본 파일
├── evidence/                            # 문헌 분석 요약 (9 주제)
│   ├── README.md                        # 9 주제 인덱스
│   ├── national_policy.md               # 국가 정책 evidence 요약
│   ├── national_policy_kpi.md           # 25 KPI (S0~S7) 정리
│   ├── development_feasibility.md       # 개발 가능성·기술 실현성
│   ├── strategy_reinforcement.md        # 9 주제 보강 결과 요약
│   ├── hypothesis_h1_h7.md              # 학습환경 가설 evidence
│   ├── role_taxonomy.md                 # 역할 분류 evidence
│   ├── agent_taxonomy.md                # 9 에이전트 카테고리 evidence
│   └── component_evidence_map.md        # 7-Layer ↔ 문헌 매핑
└── patches/                             # 시나리오·기능 패치 자료
    ├── README.md
    ├── scenario_kpi_rows.html           # 8 시나리오 × 25 KPI 행 모음
    ├── intl_policy_section.html         # 국제 정책 정당화 절
    ├── falsifiability_citations.md      # H1~H7 반증 임계 학술 근거
    └── traceability_matrix.json         # 100 기능 ↔ 7 가설 매트릭스
```

## 사용법

- 본문(예: `report/index.html`, `report/06_scenarios/*.html`)에서 *(문헌 분석 자료)* 라고 표기된 문장은 `docs/evidence/` 안의 해당 주제 파일을 가리킨다.
- *(컴포넌트 ↔ 문헌 매핑 자료)* 는 `docs/evidence/component_evidence_map.md` 와 `docs/patches/traceability_matrix.json` 두 파일을 함께 가리킨다.
- *(시나리오 KPI 패치)*, *(국제 정책 정당화 절)* 등은 `docs/patches/` 의 동명 파일이다.

## 자동 조회

`scripts/query_evidence.py` 를 사용하면 컴포넌트·표준·키워드별로 evidence 목록을 추출할 수 있다. 예시:

```bash
python3 scripts/query_evidence.py --component learning_activity_registry
python3 scripts/query_evidence.py --standard "xAPI"
python3 scripts/query_evidence.py --keyword "scaffolding"
```

## 데이터 가공 방침

- 모든 외부 학술 인용(저자·연도·URL)은 원문 그대로 보존한다.
- 내부 작업 정보(파일 절대 경로, 워킹 폴더명, 트랙 번호 등)는 모두 제거한 공개판이다.
- 단정·평서형 한국어 문체를 유지한다.
