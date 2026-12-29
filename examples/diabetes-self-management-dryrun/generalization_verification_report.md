# 일반화 검증 리포트 — 제2형 당뇨병 자가관리 앱 Dry-Run

- **검증 일자**: `2026-12-29`
- **검증 대상**: 공통 코어(`universal-skills/` · `chatgpt-edu-pack/`) + 가상 도메인 팩([domain_profile.md](domain_profile.md))
- **검증 목적**: 이명·메니에르병에서 추출한 코어 하네스가 **코어 규칙·스킬을 단 한 줄도 수정하지 않고** 전혀 다른 임상 주제(제2형 당뇨병 자가관리 앱)에 그대로 작동하는지 확인.

---

## 1. 7개 코어 스킬 이식성 점검 결과

| 코어 스킬 | 당뇨병 Dry-Run 적용 결과 | 코어 수정 필요 여부 |
|---|---|---|
| `domain-pack-init` | `domain_profile.md` 7개 섹션 슬롯(Red Flags: 저혈당/DKA, 지침: KDA/ADA, 지표: HbA1c/SDSCA/DES-SF, PCC, DB)에 100% 자연 매핑됨 | **불필요 (0줄 수정)** |
| `evidence-review-protocol` | JBI 3단계 검색, Known-Item Test, 플랫폼별 구문 분리, PRISMA 2020 5단위 검산, ≥75% 보정, `배정 N vs 분석 N` 분리, SR 확장 시 `RoB 2/RoBANS/MMAT` 분기가 그대로 적용됨 | **불필요 (0줄 수정)** |
| `cpg-intervention-gap` | `D1`(저혈당·DKA 응급 안내 + 프라이버시 + HCP 참여), `D2`(DSMES·약물순응도 vs 민간요법 경고), `D3`(현실적 혈당 목표 교육), `D4`(이론틀), `D5`(HbA1c MCID·SDSCA·DES-SF 분리), `D6`(CGM 급여·고령 리터러시) + `NICE ESF Tier B/C`에 그대로 적용됨 | **불필요 (0줄 수정)** |
| `evidence-suitability-audit` | 6축 감사(출처·L1–L6/GRADE·임상 직접성·개념 타당도·주장 경계·판정)가 지침/논문/KNHANES 당뇨 데이터 모두에 그대로 작동 | **불필요 (0줄 수정)** |
| `clinical-context-bridge` | FINER(PROSPERO/OSF 중복 점검) + Haynes 5S + 4대 게이트로 보완 연구(예: KNHANES 당뇨병 관리 취약군 2차 분석) 탐색 가능 | **불필요 (0줄 수정)** |
| `virtual-lab-council` | 적대적 감사관이 `[원문 대조 필요]` 미확인 DOI/MCID 슬롯을 즉시 감지하고, 실제 데이터 착수 전 원문 대조 완료를 조건(`HOLD`/`PASS WITH REVISIONS`)으로 강제 | **불필요 (0줄 수정)** |
| `research-reproducibility-log` | Amendment Log 5요소 + AI 6대 기록(2025 RAISE/ICMJE/APA 7)이 주제와 무관하게 100% 동일 작동 | **불필요 (0줄 수정)** |

---

## 2. 사실 / 해석 / 가설 분리 요약
- **사실 (Observed)**: 7개 코어 스킬과 `rules/AGENTS.md`는 당뇨병 자가관리 앱 가상 도메인 팩을 주입할 때 수정이 필요하지 않았으며, 미확인 DOI·MCID는 Law 1에 따라 `[원문 대조 필요]`로 차단되었다.
- **해석 (Interpretation)**: 공통 코어(전역 플러그인)와 주제별 도메인 팩(워크스페이스 `domain_profile.md`)의 경계가 성공적으로 분리되었다.
- **가설 (Hypothesis)**: 향후 낙상 예방, 심부전 자가돌봄, 항암 증상 관리 등 다른 간호·임상 주제에서도 동일한 2계층 패턴으로 10분 이내에 검증 하네스를 세팅할 수 있을 것이다.
