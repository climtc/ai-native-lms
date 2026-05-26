# development_feasibility — 개발 가능성·기술 실현성

본 문서는 메인 보고서의 evidence 자료다. 출처는 [상위 README](../README.md) 참조.

AI-Native LMS의 5 설계 명제별로 후보 54편(본문 확보 47편, evidence span 283건) 중 핵심 근거를 정리한다.

---

## A. 학습활동 단위(Learning Activity Unit) 모델링

설계 명제. AI-Native LMS는 과목 페이지보다 학습활동, 과제, 도구 실행, 평가 증거, 자격 기록 단위를 중심으로 설계되어야 한다.

연결 컴포넌트: `learning_activity_registry`, `assessment_evidence_store`, `lms_sis_interoperability_adapter`.

| 출처 | 연도 | 등급 | URL |
|------|------|------|-----|
| 1EdTech, *CASE 1.1 Standard Empowers Educators to Connect Learning Standards with Courses* | 2025 | A | https://www.1edtech.org/1edtech-article/new-case-11-standard-empowers-educators-to-connect-learning-standards-with-courses |
| Education and Information Technologies, *A Theoretical and Empirical Analysis of Tensions Between Learning Objects and Constructivism* | 2025 | A | https://link.springer.com/article/10.1007/s10639-025-13636-z |
| arXiv, *AI-driven Formative Assessment and Adaptive Learning in Data-Science Education: Evaluating an LLM-powered Virtual Teaching Assistant* | 2025 | A | https://arxiv.org/abs/2509.20369 |
| arXiv, *Designing LMS and Instructional Strategies for Integrating Generative-Conversational AI* | 2025 | A | https://arxiv.org/abs/2509.00709 |
| arXiv, *Learning Context: A Unified Framework and Roadmap for Context-Aware AI in Education* | 2025 | A | https://arxiv.org/abs/2512.24362 |
| Learner Studio, *The Future Tech Stack: Reimagining Requirements for Learner-Centered Futures* | 2025 | A | https://thelearnerstudio.org/wp-content/uploads/2025/10/Learner-Studio-The-Future-Tech-Stack-Reimagining-Requirements-for-Learner-Centered-Futures.pdf |
| 1EdTech, *Competencies and Academic Standards Exchange (CASE) Specification* | 2024 | A | https://www.imsglobal.org/spec/case/v1p1 |
| Scientific Reports, *Putting ICAP to the Test: How Technology-Enhanced Learning Activities Are Related to Cognitive and Affective-Motivational Learning Outcomes* | 2024 | A | https://www.nature.com/articles/s41598-024-66069-y.pdf |
| iJOE/RWTH Aachen, *xAPI Made Easy: A Learning Analytics Infrastructure for Interdisciplinary Projects* | 2022 | A | https://publications.rwth-aachen.de/record/861310/files/861310.pdf |
| arXiv, *Integrating Generative AI into LMS: Reshaping Learning and Instructional Design* | 2025 | B | https://arxiv.org/abs/2510.18026 |

---

## B. AI-Native·Agentic Learning Platform 구현·평가

설계 명제. AI-Native LMS는 단일 챗봇이 아니라 플랫폼 수준의 에이전트 오케스트레이션, 평가, 운영 구조를 가져야 한다.

연결 컴포넌트: `tool_agent_connector_layer`, `learning_workspace`, `governance_audit_safety_layer`.

| 출처 | 연도 | 등급 | URL |
|------|------|------|-----|
| arXiv, *ITAS: A Multi-Agent Architecture for LLM-Based Intelligent Tutoring* | 2026 | A | https://arxiv.org/abs/2604.24808 |
| arXiv/Stanford SCALE, *Conversational Education at Scale: A Multi-LLM Agent Workflow for Procedural Learning and Pedagogic Quality Assessment* | 2025 | A | http://arxiv.org/pdf/2507.05528v1 |
| arXiv, *GraphMASAL: A Graph-based Multi-Agent System for Adaptive Learning* | 2025 | A | https://arxiv.org/abs/2511.11035 |
| Discover AI, *Explainable Educational Assistant Integrated in Moodle: Automated Semantic Assessment and Adaptive Tutoring based on NLP and XAI* | 2025 | A | https://link.springer.com/article/10.1007/s44163-025-00438-y |
| npj Digital Medicine, *A Generative AI Teaching Assistant for Personalized Learning in Medical Education* | 2025 | A | https://www.nature.com/articles/s41746-025-02022-1.pdf |
| arXiv, *Are Agents Ready to Teach? A Multi-Stage Benchmark for Real-World Teaching Workflows* | 2026 | A | https://arxiv.org/abs/2603.08323 |
| arXiv, *EduVerse: A User-Defined Multi-Agent Simulation Space for Education Scenario* | 2025 | A | https://arxiv.org/abs/2510.05650 |
| arXiv, *AgentTutor: Empowering Personalized Learning with Multi-Turn Interactive Teaching* | 2026 | A | https://arxiv.org/abs/2601.04219 |
| arXiv, *CodeEdu: A Multi-Agent Collaborative Platform for Personalized Coding Education* | 2025 | A | https://arxiv.org/abs/2507.13814 |
| Frontiers in Education, *Building Responsible AI Chatbot Platforms in Higher Education: An Evidence-based Framework from Design to Implementation* | 2025 | B | https://www.frontiersin.org/articles/10.3389/feduc.2025.1604934/full |

---

## C. 교육 데이터 인프라·학습기록·이벤트 스트림

설계 명제. AI 에이전트가 학습자를 지원하려면 표준화된 이벤트, 학습기록, 데이터 품질, 분석 인프라가 필요하다.

연결 컴포넌트: `assessment_evidence_store`, `credential_learning_record_service`, `lms_sis_interoperability_adapter`.

| 출처 | 연도 | 등급 | URL |
|------|------|------|-----|
| arXiv, *Evolution of A4L: A Data Architecture for AI-Augmented Learning* | 2025 | A | https://arxiv.org/abs/2511.11877 |
| 1EdTech/LAB-C, *Six Steps for Effective Learning Analytics Implementation in Postsecondary Education* | 2025 | A | https://www.1edtech.org/sites/default/files/media/docs/2025/Six%20Steps%20for%20Effective%20Learning%20Analytics.pdf |
| 1EdTech, *Caliper Analytics Specification v1.2* | 2024 | A | https://www.imsglobal.org/spec/caliper/v1p2 |
| 1EdTech/Unizin, *1EdTech Caliper Analytics and Unizin's Data Platform* | 2025 | A | https://www.imsglobal.org/event/1edtech-caliper-analytics-and-unizins-data-platform-enabling-big-solution-big-data |
| Research and Practice in Technology Enhanced Learning, *Extract Instructional Process from xAPI Log Data: A Case Study in Japanese Junior High School* | 2025 | A | https://rptel.apsce.net/index.php/RPTEL/article/download/2025-20013/2025-20013/3857 |
| IEEE/ADL, *Experience API (xAPI) Standard* | 2024 | A | https://github.com/adlnet/xAPI-Spec |
| EdTech for Learning, *Open Analytics Infrastructure* | 2025 | A | https://edtechforlearning.org/projects-analytics/ |
| 1EdTech, *Edu-API: A Standard Model for the Integration of Core Education Enterprise Data* | 2025 | B | https://www.1edtech.org/sites/default/files/media/docs/2024/Edu-API.pdf |

---

## D. 교수자 업무 재설계와 AI 코파일럿

설계 명제. AI-Native LMS는 교수자의 설계·피드백·평가·검토 업무를 대체보다 증강과 감독 중심으로 재설계해야 한다.

연결 컴포넌트: `learning_activity_registry`, `assessment_evidence_store`, `governance_audit_safety_layer`.

| 출처 | 연도 | 등급 | URL |
|------|------|------|-----|
| arXiv, *Teaching the Teachers: Building Generative AI Literacy in Higher Ed Instructors* | 2025 | A | https://arxiv.org/abs/2509.11999 |
| ACL Anthology, *Implementation Considerations for Automated AI Grading of Student Work* | 2025 | A | https://aclanthology.org/2025.aimecon-main.2.pdf |
| IJCAI, *Enhancing Automated Grading in Science Education through LLM-Driven Causal Reasoning and Multimodal Analysis* | 2025 | A | https://www.ijcai.org/proceedings/2025/1150.pdf |
| arXiv, *Hybrid Instructor AI Assessment in Academic Projects: Efficiency, Equity, and Methodological Lessons* | 2025 | A | https://arxiv.org/abs/2510.22286 |
| International Journal of Educational Technology in Higher Education, *Co-designing AI-powered Learning Analytics: Bringing Students and Teachers Together* | 2025 | A | https://link.springer.com/article/10.1186/s41239-025-00572-8 |
| EdWorkingPapers, *Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise* | 2025 | A | https://edworkingpapers.com/ai24-1054 |
| Journal of Innovation in Polytechnic Education, *Faculty Adoption of Generative Artificial Intelligence in a Canadian Higher Education Institution* | 2025 | A | https://jipe.ca/index.php/jipe/article/download/245/128/1732 |
| ASEAN Journal of Engineering Education, *AI-Marking Assistant: A Web-Based Application for Human-in-the-loop GAI Assisted Assessment Marking and Feedback* | 2025 | B | https://ajee.utm.my/index.php/ajee/article/download/213/148/1781 |

---

## E. 생성형 UI·엔드유저 프로그래밍·학생 제작 앱

설계 명제. AI-Native LMS의 사용자 경험은 동영상·텍스트 소비에서 생성형 UI, 데이터 실습, 학습자 제작 앱으로 이동할 수 있다.

연결 컴포넌트: `learner_built_app_studio`, `ai_data_lab`, `learning_workspace`.

| 출처 | 연도 | 등급 | URL |
|------|------|------|-----|
| arXiv, *Generative Interfaces for Language Models* | 2025 | A | https://arxiv.org/abs/2508.19227 |
| arXiv, *AIAP: A No-Code Workflow Builder for Non-Experts with Natural Language and Multi-Agent Collaboration* | 2025 | A | https://arxiv.org/abs/2508.02470 |
| arXiv, *Not Everyone Wins with LLMs: Behavioral Patterns and Pedagogical Implications in AI-assisted Data Analysis* | 2025 | A | https://arxiv.org/abs/2509.21890 |
| arXiv, *TableTalk: Scaffolding Spreadsheet Development with a Language Agent* | 2025 | A | https://arxiv.org/abs/2502.09787 |
| Journal of Learning Analytics, *AI-Assisted Co-Creation: Bridging Skill Gaps in Student-Generated Content* | 2025 | A | https://learning-analytics.info/index.php/JLA/article/view/8601 |
| CHI/arXiv, *Generative and Malleable User Interfaces with Generative and Evolving Task-Driven Data Model* | 2025 | A | https://arxiv.org/abs/2503.04084 |
| Microsoft Research/CHI, *Canvil: Designerly Adaptation for LLM-Powered User Experiences* | 2025 | A | https://www.microsoft.com/en-us/research/publication/canvil-designerly-adaptation-for-llm-powered-user-experiences/ |
| Apple Machine Learning Research, *UICoder: Finetuning Large Language Models to Generate User Interface Code through Automated Feedback* | 2025 | A | https://machinelearning.apple.com/research/uicoder |
| arXiv, *Aptly: Making Mobile Apps from Natural Language* | 2024 | A | https://arxiv.org/abs/2405.00229 |

---

## 본 시스템 정렬

| 명제 | 본문 적용 |
|------|----------|
| A 학습활동 단위 | L2 Activity Registry · 100 기능 카테고리 1·8 시나리오 |
| B Agentic Platform | L3 Tool/Agent Connector · Agent Roster Bar · Workbench 데모 |
| C 데이터 인프라 | L4 Evidence Store · L5 LMS/SIS Adapter · co-refer sync |
| D 교수자 코파일럿 | 100 기능 카테고리 4·5 · H5 가설 · 시나리오 2·4 |
| E 생성형 UI | L6 Learning Workspace · Learner-Built App Studio · 시나리오 3 |
