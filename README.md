# AI-Native LMS — Research Report v1.3 (Public Edition)

> **Vision (EN).** Re-design the Learning Management System *from scratch* around AGI-grade Foundation Models as first-class citizens, so that learner, instructor, and administrator conditions generate the appropriate learning experience rather than fitting users into pre-built page templates.
>
> **비전 (KR).** AGI 급 파운데이션 모델을 1급 시민으로 통합하여 학습관리시스템(LMS)을 *처음부터* 재설계한다. 학습자·교수자·관리자의 조건이 적절한 학습 경험을 *생성*하도록 만든다. 사용자를 기존 페이지 양식에 맞추지 않는다.

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC--BY--4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Version](https://img.shields.io/badge/version-v1.3-blue.svg)](./CITATION.cff)
[![Report](https://img.shields.io/badge/HTML%20report-report%2Findex.html-green.svg)](./report/index.html)

---

## At a glance

**EN.** This repository hosts a public research report on the design, roadmap, and policy alignment of an AI-Native Learning Management System. The report advances eight testable hypotheses backed by 107 academic sources, instantiates them in eight application scenarios aligned with Korean national education policies, and grounds them in a seven-layer architecture with one hundred foundational features distributed across ten categories. The work is intended for researchers in educational technology, multi-agent systems, and AI policy; for instructional designers and learning engineers building next-generation platforms; and for policy analysts comparing platform design choices against international AI-in-education frameworks.

**한글.** 본 저장소는 AI-Native 학습관리시스템(LMS)의 설계·로드맵·정책 정렬에 관한 공개 연구 보고서를 담는다. 보고서는 학습환경 가설 7건과 정책 메타 가설 1건으로 구성된 검증 가능한 가설 8건을 제시한다. 107편의 학술 출처가 이를 뒷받침한다. 8개 적용 시나리오는 한국 교육 정책과 정렬한다. 7계층 아키텍처와 10개 범주 100개 기초 기능이 그 토대를 이룬다. 본 보고서는 교육공학·다중 에이전트 시스템·AI 정책 분야 연구자, 차세대 플랫폼을 구축하는 교수설계자와 학습공학자, 국제 AI 교육 프레임워크와 플랫폼 설계 선택을 비교하는 정책 분석자를 대상으로 한다.

---

## Quick links

**EN.**
- Main report: [`report/index.html`](./report/index.html)
- One-pager: [`report/00_one_pager_v1.html`](./report/00_one_pager_v1.html)
- Citation metadata: [`CITATION.cff`](./CITATION.cff), [`CITATION.bib`](./CITATION.bib)
- License: [`LICENSE`](./LICENSE) (CC-BY-4.0)
- Contribute: [`CONTRIBUTING.md`](./CONTRIBUTING.md)
- Code of Conduct: [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md)
- Support the project: [`FUNDING.md`](./FUNDING.md)

**한글.**
- 메인 보고서: [`report/index.html`](./report/index.html)
- 1-페이저: [`report/00_one_pager_v1.html`](./report/00_one_pager_v1.html)
- 인용 메타데이터: [`CITATION.cff`](./CITATION.cff), [`CITATION.bib`](./CITATION.bib)
- 라이선스: [`LICENSE`](./LICENSE) (CC-BY-4.0)
- 기여 안내: [`CONTRIBUTING.md`](./CONTRIBUTING.md)
- 행동 강령: [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md)
- 프로젝트 후원: [`FUNDING.md`](./FUNDING.md)

---

## Repository Structure

**EN.** The repository is organized around a single HTML report bundle and minimal supporting metadata.

**한글.** 저장소는 단일 HTML 보고서 묶음과 최소한의 보조 메타데이터를 중심으로 구성한다.

```
ai-native-lms/
├── report/                  # Main HTML report (23 files)
│   ├── index.html
│   ├── 00_one_pager_v1.html
│   ├── 04_features/         # 100 features (10 categories)
│   ├── 05_demo_embedded.html
│   ├── 06_scenarios/        # 8 application scenarios
│   ├── 08_pipeline_explorer.html
│   ├── 09_agent_simulator.html
│   └── assets/
├── docs/                    # Evidence summaries, patches
├── scripts/                 # Public utility scripts
├── CITATION.cff             # Citation metadata
├── CITATION.bib             # BibTeX entry
└── LICENSE                  # CC-BY-4.0
```

---

## What is inside the report

**EN.** Version 1.3 of the report covers the following blocks.

- **Eight hypotheses.** Seven learning-environment hypotheses (H1 Multi-Agent-per-User, H2 Ephemeral Scaffolding, H3 Novel Learning Experience, H4 Common Elements of Learning Experience, H5 Curriculum as a Set of Learning Experiences, H6 Real-World Problems in Sandboxes, H7 High-Resolution Behavioral Learning Data) plus one policy-meta hypothesis (H8) on platform design as policy infrastructure. Backed by 107 academic sources.
- **Eight application scenarios.** Shared University, Pre-Service Teacher Education, AI Literacy, Adjunct Faculty Law, High School Credit System, K-MOOC, Cross-Role Learning Community, Agent Swarm Workspace.
- **Seven-layer architecture.** L1 Domain Core, L2 Foundation Models, L3 LLM Gateway, L4 Agent Runtime, L5 Pedagogical Orchestration, L6 Adaptive UX / Generative UI, L7 Governance & Safety. Nine agent categories operate across these layers.
- **One hundred foundational features.** Distributed across ten categories: Identity & Org, Content, Assignment & Quiz, Discussion & Collaboration, Assessment & Grading, Analytics & Dashboard, Communication & Notification, Governance & Safety, Interop & Standards, Admin & Operations.
- **Three-stage roadmap.** Stage 1 (2026) rapid build and Time-to-First-Agent under thirty minutes; Stage 2 (2027) internal ecosystem of ten thousand agents; Stage 3 (2028 and beyond) modular external deployment via LTI, integration, and SaaS.
- **Twenty-five policy KPIs.** Organized across S0 through S7 strands, with explicit international policy justification and a Stage 4 policy-validation track.
- **Cross-cutting threads.** Change management, procurement, observability, and falsifiability are treated as first-class academic constraints rather than implementation afterthoughts.
- **Eleven design principles.** P1 through P11, applied as decision filters throughout the architecture and feature catalog.

**한글.** 보고서 v1.3은 다음 블록을 다룬다.

- **가설 8건.** 학습환경 가설 7건(H1 사용자별 다중 에이전트, H2 일회용 발판, H3 새로운 학습 경험, H4 학습 경험 공통 요소, H5 학습 경험의 집합으로서의 교육과정, H6 샌드박스 속 실세계 문제, H7 고해상도 행동 학습 데이터)과 정책 메타 가설 1건(H8 정책 인프라로서의 플랫폼 설계)으로 구성한다. 학술 출처 107편이 이를 뒷받침한다.
- **적용 시나리오 8건.** 공유대학, 예비교원 양성, AI 리터러시, 강사법, 고교학점제, K-MOOC, 역할 교차 학습 공동체, 에이전트 군집 작업공간.
- **7계층 아키텍처.** L1 도메인 코어, L2 파운데이션 모델, L3 LLM 게이트웨이, L4 에이전트 런타임, L5 교수설계 오케스트레이션, L6 적응형 UX·생성형 UI, L7 거버넌스·안전. 9개 에이전트 범주가 이들 계층을 가로질러 동작한다.
- **기초 기능 100건.** 10개 범주에 분포한다. 정체성·조직, 콘텐츠, 과제·퀴즈, 토론·협업, 평가·채점, 분석·대시보드, 소통·알림, 거버넌스·안전, 상호운용·표준, 관리·운영.
- **3단계 로드맵.** Stage 1(2026)은 빠른 구축과 첫 에이전트 생성 30분 이내. Stage 2(2027)는 내부 1만 에이전트 생태계. Stage 3(2028~)은 LTI·통합·SaaS를 통한 모듈식 외부 배포.
- **정책 KPI 25건.** S0~S7 트랙으로 구성한다. 국제 정책 정당화와 Stage 4 정책 검증 트랙을 명시한다.
- **횡단 주제.** 변화관리, 조달, 관찰가능성, 반증가능성을 구현 후속 과제가 아니라 1급 학술 임계로 다룬다.
- **설계 원리 11건.** P1~P11. 아키텍처와 기능 카탈로그 전반에 결정 필터로 적용한다.

---

## Status — Demo Mode

**EN.** Interactive pages in the report (`05_demo_embedded.html`, `08_pipeline_explorer.html`, `09_agent_simulator.html`) currently run as UI-only demonstrations. Real LLM API calls are intentionally disabled in the Public Edition. The interactive surfaces illustrate the intended interaction grammar, agent role assignments, and pipeline transitions, but do not contact external model providers. Live model integration will be activated once operational funding for API usage, hosting, and maintenance is secured. See [`FUNDING.md`](./FUNDING.md) for the funding plan and supporter channels.

**한글.** 보고서의 인터랙티브 페이지(`05_demo_embedded.html`, `08_pipeline_explorer.html`, `09_agent_simulator.html`)는 현재 UI 전용 시연으로 동작한다. 실제 LLM API 호출은 Public Edition에서 의도적으로 비활성화한다. 인터랙티브 화면은 의도한 상호작용 문법, 에이전트 역할 배정, 파이프라인 전이를 예시한다. 외부 모델 제공자에는 접속하지 않는다. 라이브 모델 연동은 API 사용, 호스팅, 유지보수에 필요한 운영 재원이 확보된 이후 활성화한다. 후원 계획과 지원 채널은 [`FUNDING.md`](./FUNDING.md)를 참조한다.

---

## How to read the report

**EN.**
1. Start with [`report/00_one_pager_v1.html`](./report/00_one_pager_v1.html) for a single-page overview.
2. Open [`report/index.html`](./report/index.html) for the full table of contents.
3. For the architecture, follow the layer model from L1 to L7.
4. For the feature catalog, browse [`report/04_features/`](./report/04_features/) by category.
5. For scenario fit, open [`report/06_scenarios/`](./report/06_scenarios/) and select the most relevant case.
6. For interactive exploration, open the pipeline explorer and agent simulator pages.

**한글.**
1. [`report/00_one_pager_v1.html`](./report/00_one_pager_v1.html)에서 한 페이지 개요를 먼저 읽는다.
2. [`report/index.html`](./report/index.html)에서 전체 목차를 연다.
3. 아키텍처는 L1부터 L7까지 계층 모델을 따라 읽는다.
4. 기능 카탈로그는 [`report/04_features/`](./report/04_features/)에서 범주별로 살펴본다.
5. 시나리오 적합도는 [`report/06_scenarios/`](./report/06_scenarios/)에서 해당 사례를 선택한다.
6. 인터랙티브 탐색은 파이프라인 익스플로러와 에이전트 시뮬레이터 페이지에서 수행한다.

---

## Citation

**EN.** If you use this report in academic or policy work, please cite it via [`CITATION.cff`](./CITATION.cff) or the BibTeX entry in [`CITATION.bib`](./CITATION.bib).

```bibtex
@techreport{wanchul2026ainativelms,
  author      = {Lim, WanChul},
  title       = {{AI-Native LMS}: Vision, Roadmap, Foundational Features, and Implementation Strategy},
  year        = {2026},
  version     = {1.3},
  institution = {AI-Native LMS Research},
  url         = {https://github.com/climtc/ai-native-lms}
}
```

**한글.** 본 보고서를 학술·정책 작업에 사용할 경우 [`CITATION.cff`](./CITATION.cff) 또는 [`CITATION.bib`](./CITATION.bib)의 BibTeX 항목을 통해 인용한다.

---

## License

**EN.** This work is licensed under the Creative Commons Attribution 4.0 International License (CC-BY-4.0). You are free to share and adapt the material for any purpose, including commercial use, provided you give appropriate credit, link to the license, and indicate if changes were made. Full text is in [`LICENSE`](./LICENSE).

**한글.** 본 저작물은 크리에이티브 커먼즈 저작자표시 4.0 국제 라이선스(CC-BY-4.0)로 배포한다. 적절한 출처 표기, 라이선스 링크, 변경 사항 명시 의무를 지키면 상업적 이용을 포함한 어떤 목적으로든 자료를 공유·변형할 수 있다. 전체 약관은 [`LICENSE`](./LICENSE) 파일에 있다.

---

## Contributing

**EN.** Contributions are welcome in the form of issues, pull requests, and documentation improvements. See [`CONTRIBUTING.md`](./CONTRIBUTING.md) for the contribution workflow, style conventions, compliance summary, and PR checklist. All contributors agree to the [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md).

**한글.** 이슈, 풀 리퀘스트, 문서 개선 형태의 기여를 환영한다. 기여 워크플로, 스타일 규약, 컴플라이언스 요약, PR 체크리스트는 [`CONTRIBUTING.md`](./CONTRIBUTING.md)를 참조한다. 모든 기여자는 [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md)에 동의한다.

---

## Contact

**EN.** Questions, corrections, citations of new evidence, and collaboration requests are routed through the project issue tracker.

- Issues: [GitHub Issues](../../issues)
- Discussions: [GitHub Discussions](../../discussions)

**한글.** 질문, 정정, 새로운 근거 인용 제안, 협업 요청은 프로젝트 이슈 트래커로 접수한다.

- 이슈: [GitHub Issues](../../issues)
- 토론: [GitHub Discussions](../../discussions)

---

## Acknowledgments

**EN.** This report builds on the work of researchers in educational technology, multi-agent systems, generative interfaces, learning analytics, and AI-in-education policy. The 107 academic sources cited in the report and the international policy frameworks referenced in the policy track form the empirical and normative foundation of this work. The author thanks the open-standards communities behind LTI Advantage, xAPI, Caliper, OneRoster, CLR, and CASE for the interoperability vocabulary on which the architecture depends.

**한글.** 본 보고서는 교육공학, 다중 에이전트 시스템, 생성형 인터페이스, 학습분석, AI 교육 정책 분야 연구자들의 작업 위에 서 있다. 보고서가 인용한 학술 출처 107편과 정책 트랙이 참조한 국제 정책 프레임워크가 본 작업의 실증적·규범적 토대를 이룬다. 아키텍처가 의존하는 상호운용 어휘를 제공한 LTI Advantage, xAPI, Caliper, OneRoster, CLR, CASE 공개 표준 커뮤니티에 감사한다.

---

*AI-Native LMS Research — Public Edition v1.3 — 2026-05-26*
