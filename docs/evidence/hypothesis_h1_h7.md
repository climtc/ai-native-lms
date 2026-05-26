# hypothesis_h1_h7 — 학습환경 가설 evidence

본 문서는 메인 보고서의 evidence 자료다. 출처는 [상위 README](../README.md) 참조.

본 보고서가 다루는 학습환경 가설 H1~H7(및 H8 정책 메타 가설)의 학술 근거다. 후보 seed 22편, 본문 분석 18편, evidence span 323건.

---

## H1. Multi-Agent per User

명제. AI-Native LMS에서는 한 명의 사용자를 지원하기 위해 다양한 에이전트가 생성/호출/조합된다.

| 출처 | 연도 | 등급 | 본문 신호 |
|------|------|------|-----------|
| *AI Agents in Education: Four Trends and a Practical Workflow* | 2025 | A | multi_agent, scaffolding, lms |
| *AgentTutor: Empowering Personalized Learning with Multi-Turn Interactive Teaching* | 2026 | A | multi_agent, scaffolding, lms |
| *CodeEdu: A Multi-Agent Collaborative Platform for Personalized Coding Education* | 2025 | A | multi_agent, scaffolding, lms |
| *Evolution of AI in Education: Agentic Workflows* | 2025 | A | multi_agent, scaffolding |
| *FACET: Teacher-Centred LLM-Based Multi-Agent Systems—Towards Personalized Educational Worksheets* | 2025 | A | multi_agent, lms |
| *GraphMASAL: A Graph-based Multi-Agent System for Adaptive Learning* | 2025 | A | multi_agent, scaffolding |
| *ITAS: A Multi-Agent Architecture for LLM-Based Intelligent Tutoring* | 2026 | A | multi_agent, lms |

설계 반영. 단일 챗봇이 아니라 진단·계획·튜터링·평가·피드백·교사지원 에이전트를 호출·조합하는 오케스트레이션 계층을 설계한다.

---

## H2. Ephemeral Scaffolding

명제. 한 명의 사용자를 지원하기 위해 다양한 스캐폴딩이 발생했다가 기능을 다한 뒤 사라지는 일이 반복된다.

| 출처 | 연도 | 등급 |
|------|------|------|
| *A Simulation-Based Method for Testing Collaborative Learning Scaffolds Using LLM-Based Multi-Agent Systems* | 2025 | A |
| *Design Framework for AI Scaffolding in Computational Thinking Education* | 2025 | A |
| *SAGE: AI-Driven Adaptive Scaffolding for Computer Science Education* | 2025 | A |
| *Beyond Static Hints: Adaptive Scaffolding with Generative AI* | 2025 | B |
| *Putting ICAP to the Test* (Sci Reports 2024) | 2024 | A |
| *AI-Educational Development Loop* (arXiv 2025) | 2025 | A |

설계 반영. 스캐폴딩을 영구 기능 메뉴가 아니라 학습 상태와 과업 맥락에 따라 생성·완료·소멸하는 임시 지원 객체로 모델링한다.

---

## H3. Novel Learning Experience

명제. AI-Native LMS에서는 기존 e-러닝 4 특질(상호작용·적응성·자율성·생성성)이 동시에 발현하는 새로운 학습경험이 발생한다.

대표 근거. AgentTutor 2026, CodeEdu 2025, EduVerse 2025, Conversational Education at Scale 2025, Generative Interfaces for Language Models 2025.

설계 반영. vignette 블라인드 식별 정확도 ≥ 50% 와 4 특질 중 3 개 이상 관측을 챔피언 기준으로 채택한다.

---

## H4. 학습경험 공통 요소

명제. 학습경험에는 활동·과제·도구·피드백·평가증거가 공통 단위로 묶이며, 이를 라이브러리화·인정할 수 있다.

대표 근거.
- 1EdTech *CASE 1.1* — 학습활동 ↔ 성취기준 표준
- 1EdTech *Caliper Analytics v1.2* — 학습이벤트 공통 프로파일
- Stanford SCALE *Practical Guide for Formative Assessment* 2025
- arXiv *AI-driven Formative Assessment in Data-Science Education* 2025
- Scientific Reports *ICAP × Technology-Enhanced Learning* 2024

---

## H5. 교육과정 = 학습경험 집합

명제. 교육과정은 더 이상 과목·강좌 shell이 아니라 학습경험 단위의 집합으로 재정의된다.

대표 근거.
- Learner Studio *Future Tech Stack* 2025
- arXiv *Integrating Generative AI into LMS* 2025
- OECD *International Summit of the Teaching Profession 2026*
- Europass *European Learning Model v3.3* 2025
- 1EdTech *Building the Learning Ecosystem with Open Standards* 2025

---

## H6. 샌드박스 = 현실 문제

명제. 학습은 폐쇄형 모의가 아니라 실제 데이터·실제 도구·실제 이해관계자가 결합한 현실 문제에서 일어난다.

대표 근거.
- arXiv *EduVerse: User-Defined Multi-Agent Simulation Space* 2025
- arXiv *Are Agents Ready to Teach?* 2026 (벤치마크)
- IBM *ST-WebAgentBench* 2025
- EdWorkingPapers *Tutor CoPilot* 2025
- npj Science of Learning *K-12 ITS Systematic Review* 2025

---

## H7. 학생 행위 고해상도 데이터

명제. AI-Native LMS는 학습자 행동·인지·정서·산출물을 고해상도·표준 기반 이벤트 스트림으로 수집·분석한다.

대표 근거.
- 1EdTech *Caliper Analytics v1.2*
- IEEE/ADL *xAPI Standard*
- arXiv *Evolution of A4L: Data Architecture for AI-Augmented Learning* 2025
- arXiv *Beyond Black-Box Benchmarking: Observability of Agentic Systems* 2025
- arXiv *AgentSight: System-Level Observability for AI Agents Using eBPF* 2025

---

## H8. (정책 메타 가설) 국가수준 정당화

명제. AI-Native LMS 정책은 사용량이 아니라 학습성과·고차사고·AI 리터러시·교수자 업무·접근성 격차 감소·사고 대응 KPI로 검증되어야 한다.

근거. OECD/EC/Code.org *AI Literacy Framework 2025*, UNESCO *AI and Education: Protecting the Rights of Learners 2025*, NIST *AI RMF GenAI Profile 2024*, U.S. OMB *M-25-22 2025*. 자세한 KPI 분해는 [`national_policy_kpi.md`](national_policy_kpi.md) 참조.

---

## 반증 임계 학술 근거

H1~H7 의 반증 임계는 Cohen(1988), Hart & Staveland(1988), Landis & Koch(1977), Hattie(2009), Rogers(2003) 5 가지 학술 통상 기준에 정렬되어 있다. 자세한 수치 근거는 [`docs/patches/falsifiability_citations.md`](../patches/falsifiability_citations.md) 참조.
