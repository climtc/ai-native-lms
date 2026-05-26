# role_taxonomy — 학습자/교수자/관리자 외 역할 모델

본 문서는 메인 보고서의 evidence 자료다. 출처는 [상위 README](../README.md) 참조.

47 편 본문 분석, 33 편 추출, 746 evidence span 기반의 사용자 역할 모델 분포.

## 4 역할 모델

| 모델 | 빈도 | 핵심 주장 |
|------|------|-----------|
| `triadic` | 4 | 학습자·교수자·관리자 3 인 모델로 충분 |
| `expanded_triadic` | 19 | 위 3 인 + 보조강사·조교·LMS 관리자·데이터 담당 등 *권한 분화* |
| `dynamic_overlapping` | 8 | 동일 사용자가 맥락에 따라 역할이 *유동·중첩* |
| `agent_mediated` | 2 | 인간 역할 외 *에이전트가 매개자/대리자* 로 등장 |

## 아키텍처 해석

증거는 학생·교수자·시스템 관리자를 *초기 UX와 접근제어의 진입점* 으로 사용하는 것을 지지한다. 동시에 AI-Native LMS 설계는 *행동·책임·데이터 권한·AI 에이전트 위임* 을 이 고정 사용자 라벨과 *별개의 차원* 으로 모델링해야 함을 보여준다.

## 본 시스템 정렬

- DESIGN_PRINCIPLES P1 *역할 분화* — `expanded_triadic` 근거.
- DESIGN_PRINCIPLES P2 *역할 유동성* — `dynamic_overlapping` 근거 → 시나리오 7 "역할 유동성".
- DESIGN_PRINCIPLES P3 *에이전트 매개* — `agent_mediated` 근거 → Agent Roster Bar · L3 Connector.
- L0 Identity Mesh — 4 모델을 모두 표현 가능한 권한·attribution 모델로 통합.

## 주요 출처(샘플)

- *AI Agents in Education: Four Trends and a Practical Workflow* 2025
- *FACET: Teacher-Centred LLM-Based Multi-Agent Systems* 2025 — 교수자 중심 + 평가자 에이전트
- *Co-designing AI-powered Learning Analytics: Bringing Students and Teachers Together* (Int. J. Educ. Tech. Higher Ed.) 2025 — 학생-교사 공동설계로 역할 확장
- *Faculty Adoption of Generative AI in a Canadian Higher Education Institution* (JIPE) 2025 — 채택 단계별 역할 진화
- *Tutor CoPilot* (EdWorkingPapers) 2025 — 인간 튜터 + AI 대리자 역할

세부 record-level 분석 및 spans는 본 보고서가 인용한 인터페이스 JSON(`role_taxonomy_evidence.json`)에 정리되어 있다.
