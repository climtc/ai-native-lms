# agent_taxonomy — 9 에이전트 카테고리

본 문서는 메인 보고서의 evidence 자료다. 출처는 [상위 README](../README.md) 참조.

후보 27편, 본문 분석 24편, evidence span 602건에서 도출한 AI-Native LMS 에이전트 9 최상위 카테고리다.

## 공통 검증 기준

- 에이전트 선택/라우팅 근거가 설명 가능한가
- 인간 감독과 책임 경계가 명시되는가
- 로그·근거·상태 변화가 추적 가능한가
- 학습효과 또는 업무효율 지표가 존재하는가

---

## A0. 오케스트레이션·맥락·메모리 에이전트

예측. 사용자·과업·권한·학습상태·도구 호출을 조율하고 세션/장기 메모리를 관리한다.

하위 역할: `session_orchestrator`, `learner_profile_manager`, `task_planner`, `memory_curator`, `agent_router`.

근거. *AgentTutor* 2026; *Evolution of AI in Education: Agentic Workflows* 2025.

---

## A1. 학습자 튜터링·스캐폴딩 에이전트

예측. 진단·힌트·설명·피드백·정서/동기 지원과 스캐폴딩 생성·소멸을 수행한다.

하위 역할: `diagnostician`, `planner`, `tutor`, `hint_generator`, `reflection_coach`, `motivation_agent`.

근거. *A Simulation-Based Method for Testing Collaborative Learning Scaffolds* 2025; *GraphMASAL* 2025; *SAGE: AI-Driven Adaptive Scaffolding for Computer Science Education* 2025.

---

## A2. 교수설계·학습활동 저작 에이전트

예측. 교육과정·성취기준·학생 상태·교사 의도를 바탕으로 학습활동·과제·자료·워크시트를 생성·수정한다.

하위 역할: `activity_designer`, `worksheet_generator`, `curriculum_mapper`, `content_generator`, `pedagogical_reviewer`.

근거. *EduPlanner: LLM-Based Multi-Agent Systems for Customized and Intelligent Instructional Design* 2025; *FACET: Teacher-Centred LLM-Based Multi-Agent Systems* 2025; *Enabling Multi-Agent Systems as Learning Designers* (Stanford SCALE) 2025.

---

## A3. 평가·피드백·증거 에이전트

예측. 형성/총괄 평가·자동채점·루브릭 적용·증거 수집·피드백 생성·교사용 판독을 지원한다.

하위 역할: `grader`, `rubric_judge`, `feedback_agent`, `evidence_collector`, `assessment_validator`.

근거. *Are Agents Ready to Teach? A Multi-Stage Benchmark* 2026; *Automated Coding of Content and Pedagogical Content Knowledge of Mathematics with Multi-Agent LLM* 2025; *ITAS* 2026.

---

## A4. 도구·실행·코드·데이터 에이전트

예측. 학습자·교수자의 도구 호출(코드 실행·데이터 분석·외부 API)을 안전 경계 안에서 수행한다.

근거. *CodeEdu* 2025; *TableTalk: Scaffolding Spreadsheet Development with a Language Agent* 2025; *Not Everyone Wins with LLMs* 2025.

---

## A5. 생성형 UI·학습자 제작 에이전트

예측. 학습자가 자기 필요에 맞는 앱·UI·분석물을 자연어로 만들 수 있도록 보조한다.

근거. *Generative Interfaces for Language Models* 2025; *AIAP: No-Code Workflow Builder* 2025; *Aptly: Making Mobile Apps from Natural Language* 2024; *UICoder* 2025.

---

## A6. 협업·역할·시뮬레이션 에이전트

예측. 학생 간 협력학습, 역할극, 가상 이해관계자 시뮬레이션을 운영한다.

근거. *EduVerse: User-Defined Multi-Agent Simulation Space* 2025; *Conversational Education at Scale: Multi-LLM Agent Workflow* (Stanford SCALE) 2025.

---

## A7. 관찰·감사·안전 에이전트

예측. 다른 에이전트의 trace·결과·외부 호출을 모니터링하고 안전·편향·환각·인젝션을 점검한다.

근거. *Beyond Black-Box Benchmarking: Observability of Agentic Systems* 2025; *AgentSight: System-Level Observability with eBPF* 2025; *ST-WebAgentBench* 2025; *The 2025 AI Agent Index* (MIT) 2025.

---

## A8. 학습기록·자격·외부 연결 에이전트

예측. 학습기록을 LRS·CLR·Open Badges·Edu-API 등 외부 표준으로 발행·검증한다.

근거. *Edu-API* 2025; *European Learning Model v3.3 / European Digital Credentials* 2025; *Building the Learning Ecosystem with Open Standards* (1EdTech) 2025.

---

## 본 시스템 정렬

- Agent Roster Bar — A0~A8 9 카테고리를 *항상 보이는* 인터페이스로 노출.
- Workbench 데모 — 각 카테고리 대표 에이전트의 trace·승인 게이트를 시연.
- L3 Tool/Agent Connector Layer — A4·A7 의 접점.
- L7 Governance Layer — A7 감사 에이전트와 인간감독 인터페이스.
