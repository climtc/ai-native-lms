# Contributing to AI-Native LMS

> **EN.** Thank you for considering a contribution. This document explains how to file issues, submit pull requests, and keep contributions aligned with the project's public-edition compliance rules.
>
> **한글.** 기여를 검토해 주어 감사하다. 본 문서는 이슈 작성, 풀 리퀘스트 제출, 그리고 기여가 프로젝트의 공개판 컴플라이언스 규칙과 정렬되도록 유지하는 방법을 설명한다.

---

## How to contribute

**EN.**

1. **Open an issue first.** For non-trivial changes (new content, architectural revisions, additional citations, scenario edits), please open a [GitHub Issue](../../issues) before sending a pull request so that scope and direction can be confirmed.
2. **Fork and branch.** Fork the repository, create a feature branch off `main` with a descriptive name (for example, `fix-typo-h3` or `add-scenario-microcredential`).
3. **Make focused changes.** One pull request, one concern. Keep diffs small and reviewable.
4. **Open a pull request.** Reference the related issue, complete the PR checklist below, and request review.
5. **Iterate on feedback.** Reviewers may request adjustments for clarity, citation precision, or compliance with public-edition rules.

**한글.**

1. **이슈를 먼저 작성한다.** 비자명한 변경(새 콘텐츠, 아키텍처 개정, 추가 인용, 시나리오 수정)은 풀 리퀘스트 전에 [GitHub Issue](../../issues)를 열어 범위와 방향을 확인한다.
2. **포크와 브랜치를 생성한다.** 저장소를 포크하고 `main`에서 기능 브랜치를 만든다. 브랜치 이름은 변경 의도를 드러낸다(예: `fix-typo-h3`, `add-scenario-microcredential`).
3. **변경은 한 가지에 집중한다.** 풀 리퀘스트 하나에 관심사 하나를 담는다. 차이를 작고 검토 가능하게 유지한다.
4. **풀 리퀘스트를 연다.** 관련 이슈를 참조하고, 아래 PR 체크리스트를 완료하고, 리뷰를 요청한다.
5. **피드백에 따라 반복한다.** 리뷰어는 명료성, 인용 정확성, 공개판 규칙 준수를 위한 조정을 요청할 수 있다.

---

## Types of contributions welcomed

**EN.**

- Typo fixes, broken-link repairs, and accessibility improvements in HTML pages.
- Additional academic citations that strengthen one of the eight hypotheses (H1–H8) or the policy track.
- Translations and bilingual polishing.
- Scenario refinements that improve fit with public policy documents.
- New utility scripts that operate purely on the public report bundle.
- Documentation improvements in `README.md`, `CONTRIBUTING.md`, `FUNDING.md`.

**한글.**

- HTML 페이지의 오탈자 수정, 끊어진 링크 복구, 접근성 개선.
- 가설 H1~H8 또는 정책 트랙을 강화하는 추가 학술 인용.
- 번역과 이중언어 가다듬기.
- 공공 정책 문서와의 정합성을 높이는 시나리오 보완.
- 공개 보고서 묶음만을 대상으로 동작하는 새 유틸리티 스크립트.
- `README.md`, `CONTRIBUTING.md`, `FUNDING.md`의 문서 개선.

---

## Code and content style

**EN.**

- **HTML.** Use semantic tags. Keep class names consistent with the existing report bundle. Validate accessibility (alt text on images, heading hierarchy, sufficient color contrast).
- **Korean prose.** Use declarative, definitive sentences (`~한다`, `~이다`). Avoid hedging and ornamentation. Avoid forced school metaphors and imitation of expert pedagogy register; explain IT concepts directly.
- **English prose.** Academic, professional tone. Prefer active voice. Use precise, consistent terminology for hypotheses, layers, agents, and features.
- **Citations.** Use the citation format already present in the report. Verify author, year, venue, and DOI or stable URL before submitting.

**한글.**

- **HTML.** 의미론적 태그를 사용한다. 클래스 이름은 기존 보고서 묶음과 일관되게 유지한다. 접근성을 검증한다(이미지 대체 텍스트, 표제 위계, 충분한 색 대비).
- **한국어 문체.** 단정·평서형(`~한다`, `~이다`)을 사용한다. 모호한 어법과 과장을 피한다. 학교 비유 강요와 전문가 말투 흉내를 피한다. IT 개념을 직접 평이하게 풀어쓴다.
- **영어 문체.** 학술적·전문적 어조를 사용한다. 능동태를 선호한다. 가설·계층·에이전트·기능에 대해 정확하고 일관된 용어를 사용한다.
- **인용.** 보고서에 이미 사용된 인용 형식을 따른다. 제출 전에 저자, 연도, 학술지, DOI 또는 안정적 URL을 검증한다.

---

## Compliance summary

> **EN.** The public edition follows five persistent compliance rules. A full statement lives in `PUBLIC_COMPLIANCE_RULES.md` (internal). The short version applied to contributions is:
>
> **한글.** 공개판은 5건의 영속 컴플라이언스 규칙을 따른다. 전체 진술은 `PUBLIC_COMPLIANCE_RULES.md`(내부)에 있다. 기여에 적용되는 짧은 버전은 다음과 같다.

- **R1.** No absolute filesystem paths in any committed text. / 커밋되는 모든 텍스트에 절대 파일 경로를 노출하지 않는다.
- **R2.** No internal working folder names. / 내부 작업 폴더명을 노출하지 않는다.
- **R3.** Email addresses are replaced with [GitHub Issues](../../issues). Author name is "WanChul Lim". / 이메일은 [GitHub Issues](../../issues)로 대체한다. 저자명은 "WanChul Lim"으로 표기한다.
- **R4.** No references to the internal authoring environment. / 내부 저작 환경에 대한 언급을 포함하지 않는다.
- **R5.** No real API keys; `.env.example` carries placeholders only. / 실제 API 키를 포함하지 않는다. `.env.example`에는 자리표시자만 둔다.

---

## Pull request checklist

**EN.** Before requesting review, confirm:

- [ ] The change is scoped to one concern and links to a related issue.
- [ ] HTML pages render without console errors and pass basic accessibility checks.
- [ ] Korean prose uses declarative, definitive sentences; English prose is academic and consistent.
- [ ] All new citations include author, year, venue, and a stable URL or DOI.
- [ ] Compliance rules R1 through R5 are satisfied (no absolute paths, no internal folder names, no emails, no working-environment references, no real keys).
- [ ] Updated or added files appear in the repository structure described in `README.md`.

**한글.** 리뷰 요청 전에 다음을 확인한다.

- [ ] 변경 범위가 관심사 하나에 한정되며 관련 이슈와 연결된다.
- [ ] HTML 페이지가 콘솔 오류 없이 렌더링되고 기본 접근성 점검을 통과한다.
- [ ] 한국어 문체는 단정·평서형이며 영어 문체는 학술적이고 일관된다.
- [ ] 모든 새 인용에 저자, 연도, 학술지, 안정적 URL 또는 DOI가 포함된다.
- [ ] 컴플라이언스 규칙 R1~R5를 충족한다(절대 경로·내부 폴더명·이메일·작업 환경 언급·실제 키 없음).
- [ ] 변경되거나 추가된 파일이 `README.md`의 저장소 구조에 반영된다.

---

## Proposing new academic sources

**EN.** To propose a new academic source for inclusion:

1. Open an issue with the label `evidence-proposal`.
2. Provide full bibliographic information: author(s), year, title, venue, DOI or stable URL.
3. State which hypothesis (H1–H8), scenario, layer (L1–L7), feature category, or principle (P1–P11) the source supports.
4. Include a one-paragraph summary of the source's relevance.
5. Maintainers review for fit, methodological strength, and avoidance of duplication, then decide on integration.

**한글.** 새 학술 출처의 포함을 제안하려면 다음을 따른다.

1. `evidence-proposal` 라벨로 이슈를 연다.
2. 완전한 서지 정보를 제공한다. 저자, 연도, 제목, 학술지, DOI 또는 안정적 URL.
3. 출처가 어떤 가설(H1~H8), 시나리오, 계층(L1~L7), 기능 범주, 원리(P1~P11)를 뒷받침하는지 명시한다.
4. 출처의 관련성을 한 단락 요약으로 포함한다.
5. 메인테이너가 적합성, 방법론적 강건성, 중복 회피를 검토한 뒤 통합 여부를 결정한다.

---

## Reporting security or compliance issues

**EN.** If you discover a compliance violation (for example, an absolute path or email accidentally committed), open an issue with the label `compliance` and the maintainers will prioritize it.

**한글.** 컴플라이언스 위반(예: 절대 경로나 이메일이 실수로 커밋된 경우)을 발견하면 `compliance` 라벨로 이슈를 열어 알린다. 메인테이너가 우선순위로 처리한다.

---

*Thank you for contributing. 기여에 감사한다.*
