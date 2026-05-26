# national_policy_kpi — 25 KPI (S0~S7) 정리

본 문서는 메인 보고서의 evidence 자료다. 출처는 [상위 README](../README.md) 참조.

## 연구 질문

정책이 실제로 실행된다고 가정할 때, 단계별 성공을 어떤 KPI로 검증할 수 있는가? 본 자료는 25 편 KPI 후보 문헌(본문 확보 20편, evidence span 174건)에서 도출한 25 KPI를 정책 단계 S0~S7으로 배치한 결과다.

## 정책 단계와 KPI 차원

| 단계 | 명 | 평가 차원 |
|------|----|----------|
| S0 | 정책 의제화·국가 미션 설정 | policy_alignment, public_value, equity_problem_definition |
| S1 | 거버넌스·권리·위험관리 준비 | accountability, privacy_safety, human_oversight, procurement_controls |
| S2 | 데이터·상호운용 인프라 구축 | standards_adoption, api_integration, event_stream_quality, vendor_lock_in_reduction |
| S3 | 제품 R&D·조달·품질검증 | product_safety, evidence_based_procurement, usability_accessibility, conformance_testing |
| S4 | 현장 파일럿·실험·형성평가 | pilot_coverage, learning_effectiveness, teacher_workflow, risk_incidents |
| S5 | 교원·학생 역량과 채택 | teacher_ai_competency, student_ai_literacy, adoption_quality, support_burden |
| S6 | 확산·형평성·성과 | equitable_access, outcome_gap_reduction, retention_success, cost_effectiveness |
| S7 | 지속 모니터링·감사·개선 | continuous_monitoring, auditability, model_update_governance, incident_response |

---

## S0. 정책 의제화 (4 KPI)

- `KPI-S0-01` 국가 AI·디지털교육 전략과의 정합성. 측정: 정책문서 내 목표-문제-수단 매핑, 부처·기관 간 공동 거버넌스 문서, 예산 항목 존재.
- `KPI-S0-02` 공공가치·형평성 문제정의 충실도. 측정: 지역·기관·소득·장애·학습기회 격차 baseline, 이해관계자 협의, 공개 문제정의 보고서.
- `KPI-S0-03` 정책 목표의 검증 가능성. 측정: 정책 논리모형, 산출-성과-영향 지표표, 평가데이터 소유기관, 공개 평가계획.
- `KPI-S0-04` 다년도 예산·총소유비용 반영률. 측정: 중기재정계획, TCO 산정, 연수·보안·감사 예산 비율.

근거. OECD *Digital Education Outlook 2026*; ITU/Giga *DPI for Education 2025*; World Bank *Digital Progress and Trends Report 2025*.

---

## S1. 거버넌스·권리·위험관리 (4 KPI)

- `KPI-S1-01` AI 위험관리 체계 적용률. 측정: AI RMF 체크리스트 적용, 위험등록부, 독립 검토 완료율.
- `KPI-S1-02` 학생 데이터 권리·동의·감사 가능성. 측정: 처리목록, 동의/철회 기록, 접근권한 감사로그, DPIA 완료율.
- `KPI-S1-03` 국가 AI 교육 거버넌스 운영도. 측정: 상설위원회, 회의·결정 공개, RACI 매트릭스, 분쟁 처리.
- `KPI-S1-04` 고영향 AI 출력 인간검토 보장률. 측정: 교사/관리자 확인 로그, 이의제기 절차, override 기록.

근거. OECD *Governing with Artificial Intelligence 2025*; NIST *AI RMF Generative AI Profile 2024*; UNICEF Innocenti *Guidance on AI and Children 3.0 2025*; UNICEF/UNESCO/GPA *Data Governance for EdTech 2025*.

---

## S2. 데이터·상호운용 인프라 (3 KPI)

- `KPI-S2-01` 표준 기반 학습·행정 데이터 연계율. 측정: SIS·LMS·LRS·성취/자격이 Edu-API·OneRoster·Caliper·xAPI로 연결되는 비율, conformance test 통과율.
- `KPI-S2-02` 학습 이벤트 스트림 품질. 측정: 이벤트 누락률·지연시간·actor-verb-object 유효성·LRS 수집 성공률.
- `KPI-S2-03` 기관 데이터 준비도와 프라이버시-상호운용 균형. 측정: 기관별 준비도 점수, API 보유율, DPIA, 공유협약 충족률.

근거. 1EdTech/LAB-C *Six Steps for Learning Analytics 2025*; 1EdTech *Caliper Analytics v1.2*; IEEE/ADL *xAPI Standard*; 1EdTech *Edu-API 2025*.

---

## S3. 제품 R&D·조달·품질검증 (2 KPI)

- `KPI-S3-01` 교육용 생성AI 제품 안전기준 통과율. 측정: 안전 테스트, 레드팀, 공급자 증빙, 배포 전 승인 게이트 통과율.
- `KPI-S3-02` 벤더 종속·데이터 이동성 위험 감소. 측정: 데이터/출력 권리 조항, API export 테스트, 대체 공급자 전환 시험.

근거. SETDA *Five EdTech Quality Indicators 2025*; UK DfE *Generative AI Product Safety Standards 2025*; U.S. OMB *M-25-22 Driving Efficient Acquisition of AI 2025*.

---

## S4. 현장 파일럿·실험·형성평가 (4 KPI)

- `KPI-S4-01` 파일럿 교육효과 검증 강도. 측정: 비교집단, 사전-사후, 표본 다양성, 사전등록, 효과크기·신뢰구간 보고.
- `KPI-S4-02` 교수자 업무 재설계 효과. 측정: 업무시간 diary, 과제/피드백 처리시간, 교수자 만족도, 개입 성공사례.
- `KPI-S4-03` 형성평가·피드백 즉시성과 품질. 측정: 제출-피드백 지연, 피드백 품질 루브릭, 수정·재제출률.
- `KPI-S4-04` 학습분석 기반 조기개입 효과. 측정: 위험탐지 정밀도/재현율, 개입 실행률, 회복률, 거짓경고 점검.

근거. PMC/Education Sciences *GenAI Higher-Order Thinking Meta-Analysis 2025*; arXiv/OpenReview *TEACH-AI Framework 2025*; EdWorkingPapers *Tutor CoPilot 2025*.

---

## S5. 교원·학생 역량과 채택 (3 KPI)

- `KPI-S5-01` 교원 AI 역량 달성률. 측정: 역량 기반 인증, 수행과제 평가, 수업설계 산출물, 코칭 이수율.
- `KPI-S5-02` 학생 AI 리터러시·제작 경험. 측정: AI literacy 수행평가, 제작 앱/데이터 실습 산출물, 책임 사용 루브릭.
- `KPI-S5-03` 학습활동 내 AI 리터러시 내재화율. 측정: AI 리터러시 학습목표 포함률, 과제 루브릭 반영률, 책임 사용 산출물 비율.

근거. OECD/EC/Code.org *AI Literacy Framework 2025*; UNESCO *AI Competency Framework for Teachers 2024*; EDUCAUSE *AI Landscape Study 2025*.

---

## S6. 확산·형평성·성과 (2 KPI)

- `KPI-S6-01` 접근성·형평성 격차 감소. 측정: 집단별 활성사용률, 보조기술 접근성, 학습성과 격차, 중도탈락 격차.
- `KPI-S6-02` 총소유비용 대비 교육성과. 측정: TCO, 학생 1인당 비용, 효과크기당 비용, 대체안 비교.

근거. OECD/Fondazione Agnelli *AI Adoption in Education 2025*; EDUCAUSE *Horizon Report 2025*.

---

## S7. 지속 모니터링·감사·개선 (3 KPI)

- `KPI-S7-01` 지속 모니터링·감사 이행률. 측정: 운영 대시보드, 정기 감사보고서, 모델/프롬프트 변경 이력, SLA.
- `KPI-S7-02` 사고 대응·정책학습 주기. 측정: 사고보고 건수/심각도, 평균 대응시간, 재발률, 공개된 개선조치.
- `KPI-S7-03` 공급자 투명성·감사자료 제출률. 측정: 시스템/모델카드, 처리 문서, 하청목록, 안전평가 보고서.

근거. NIST *AI RMF 1.0 (2023)*; WCET/WICHE *AI Education Policy Ecosystem Framework 2025*; AI Safety Institute *International AI Safety Report 2025*.

---

## 본문 적용

본 보고서의 *정책 성공 KPI* 표(8 시나리오 페이지) 및 *S0~S7 정책 단계 매트릭스*(index 본문)에 25 KPI ID가 1:1로 인용된다. 8 시나리오 × 3~4 KPI 매핑은 [`docs/patches/scenario_kpi_rows.html`](../patches/scenario_kpi_rows.html) 에 정리되어 있다.
