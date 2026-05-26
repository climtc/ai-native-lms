# component_evidence_map — 7-Layer 컴포넌트 ↔ 문헌 매핑

본 문서는 메인 보고서의 evidence 자료다. 출처는 [상위 README](../README.md) 참조.

본 보고서가 사용하는 7-Layer 아키텍처(L0~L7)에 부착된 표준·문헌 근거를 한 표로 정리한다.

| 컴포넌트 | 책임 | 표준 근거 | 학술 근거 |
|----------|------|----------|----------|
| **L0 Identity & Permission Mesh** | 학습자·교수자·관리자·에이전트의 신원·권한·attribution | OneRoster, OAuth 2.1, LTI 1.3 | role_taxonomy 4 모델 (47편/746 spans); *Faculty Adoption of GenAI* (JIPE 2025) |
| **L1 Encounter Layer** | 학습자가 만나는 학습경험 진입점 | LTI Resource Link, CASE | *Beyond Learning Outcomes* (arXiv 2026); *AI Literacy Framework* (OECD/EC/Code.org 2025) |
| **L2 Learning Activity Registry** | 학습활동·과제·도구 실행·평가 증거의 단위 모델 | CASE 1.1, IMS LODE, Caliper Activity | *CASE 1.1 Standard* (1EdTech 2025); *Future Tech Stack* (Learner Studio 2025); *Putting ICAP to the Test* (Sci Reports 2024) |
| **L3 Tool/Agent Connector** | MCP·LTI·외부 도구·에이전트 호출 게이트 | LTI Advantage, MCP, Caliper Sensor API | *Beyond Black-Box Benchmarking* (arXiv 2025); *AgentSight* (arXiv 2025); *ST-WebAgentBench* (IBM 2025); *2025 AI Agent Index* (MIT 2025) |
| **L4 Evidence Store / LRS** | 학습이벤트 스트림·과정증거 보관 | xAPI, Caliper Profile, IMS QTI | *Caliper Analytics v1.2* (1EdTech 2024); *xAPI Standard* (IEEE/ADL 2025); *Evolution of A4L* (arXiv 2025) |
| **L5 LMS/SIS Adapter** | 기존 LMS·SIS·재정·인사 시스템 통합 | Edu-API, OneRoster, CLR 2.0 | *Edu-API* (1EdTech 2025); *Six Steps for Learning Analytics* (1EdTech/LAB-C 2025); *Extract Instructional Process from xAPI Log Data* (RPTEL 2025) |
| **L6 Learning Workspace** | 학습자·교수자가 활동·도구·에이전트를 만나는 작업 화면 | (Workspace 자체는 공식 표준 없음) | *Generative Interfaces for Language Models* (arXiv 2025); *Canvil* (Microsoft Research/CHI 2025); *Generative and Malleable UIs* (arXiv 2025); *AIAP* (arXiv 2025) |
| **L7 Governance / Audit / Safety** | 위험관리·인간감독·감사로그·조달책임 | NIST AI RMF 1.0, NIST GenAI Profile, ISO/IEC 42001 | *NIST AI RMF 1.0* (2023); *NIST AI 600-1* (2024); *Governing with AI* (OECD 2025); *International AI Safety Report* (AISI 2025); *AI and Education: Protecting Rights of Learners* (UNESCO 2025) |
| **L8 Procurement & Compliance Profile** | 공급자 평가·계약·데이터 이동성·종료권 | OMB M-25-22, SETDA 5 Quality Indicators | *Easing the Burden on Schools* (SETDA 2025); *M-25-22* (US OMB 2025); *Generative AI Product Safety Standards* (UK DfE 2025); *2025 EdTech Guide* (Student Privacy Compass 2025) |

## 카테고리별 100 기능 매핑

100 기능과 7 가설의 정합 매트릭스는 [`docs/patches/traceability_matrix.json`](../patches/traceability_matrix.json) 에 정리되어 있다. 각 기능 ID(F-001~F-100)에 대해 H1~H7 가설별 evidence 강도(0~2)가 기록된다.

## 에이전트 카테고리와의 교차

| 에이전트 | 주 컴포넌트 |
|----------|------------|
| A0 Orchestration | L0 · L3 |
| A1 Tutoring/Scaffolding | L6 · L2 |
| A2 Learning Design | L2 · L5 |
| A3 Assessment/Feedback | L4 · L2 |
| A4 Tool/Execution | L3 · L6 |
| A5 Generative UI | L6 |
| A6 Collaboration/Sim | L6 · L3 |
| A7 Observability/Safety | L7 · L4 |
| A8 Records/Credentials | L5 · L8 |

자세한 에이전트 카테고리 정의와 근거는 [`agent_taxonomy.md`](agent_taxonomy.md), 학습환경 가설과의 정합은 [`hypothesis_h1_h7.md`](hypothesis_h1_h7.md) 참조.
