# docs/patches/

본 문서는 메인 보고서의 시나리오·기능 패치 보조 자료다. 출처는 [상위 README](../README.md) 참조.

본 디렉토리는 본 보고서의 8 시나리오·100 기능·7 가설에 *수치·법적 근거·표준 인용*을 부착한 패치성 자료를 모은다.

## 파일

| 파일 | 설명 |
|------|------|
| `scenario_kpi_rows.html` | 8 시나리오 페이지의 *정책 성공 KPI* 표에 추가되는 25 KPI 매핑 행 모음 |
| `intl_policy_section.html` | index.html 본문의 *국제 정책 정당화* 절(G1~G5 카드 + 5 영역 종합 표) |
| `falsifiability_citations.md` | H1~H7 반증 임계값에 부착할 학술 정량 근거(Cohen 1988, Landis & Koch 1977, Hattie 2009, Rogers 2003, NASA-TLX 1988 정렬) |
| `traceability_matrix.json` | 100 기능 × 7 가설 정합 매트릭스 (F-001~F-100 × H1~H7 evidence 강도 0~2) |

## 사용

- HTML 패치는 메인 보고서 빌드 과정에서 해당 시나리오 페이지/섹션의 지정 위치에 삽입된다. 외부 reader 는 본 파일 자체를 *참조 자료* 로 열람한다.
- `traceability_matrix.json` 은 `scripts/query_evidence.py --hypothesis H4` 로 가설별 기능 목록 조회가 가능하다.
