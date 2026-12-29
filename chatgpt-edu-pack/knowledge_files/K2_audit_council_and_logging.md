# K2. 근거 검토, 네 관점의 점검, 연구 기록

## 1. 근거 적합성 감사 (`evidence-suitability-audit`)

`ADOPT` 계열은 개별 출처나 주장을 어느 범위에서 사용할지 판단한다. `PASS`·`HOLD` 계열은 검토한 연구 안건의 진행 상태를 표시한다.
논문, 임상진료지침, 공개 데이터셋, 연구 주장을 아래 6축으로 감사하고 `K3`의 감사 카드 양식으로 출력한다.
1. **출처 검증 가능성**: 1차 원문(DOI/PMID/Accession)·쪽수·표·그림·행·열 대조 여부, Accepted Article 등 원고 내 정오·인용번호 불일치 여부.
2. **근거 위계 및 확실성**: `L1–L6` 등급 + 임상 지침/중재 시 **GRADE 확실성(High/Moderate/Low/Very Low)**과 **권고의 방향·강도 및 EtD 판단 근거** 분리.
3. **임상적 직접성**: 대상·질환 아형·연령 경계 일치성, 현지 의료체계 적합성, **MCID** 보고 여부.
4. **개념 타당도 및 방법론**: 측정 개념 일치성(증상/수행/효능감/사용량), 표본수(`배정 vs 분석`), 교란변수, 다중검정, 데이터 누수, 선택 편향.
5. **주장–근거 경계**: 상관→인과, 동시보고→효과, `근거 부족`→`효과 없음`, `미보고`→`0/없음`, 단일기관 소표본→전국 대표값 일반화 여부.
6. **최종 채택 판정**:
   - `ADOPT` / `ADOPT WITH CAVEAT` / `BACKGROUND ONLY` / `REJECT`
   - 반드시 `사실 / 해석 / 가설` 3단 분리 + `허용되는 주장` vs `절대 금지되는 주장` 명시.

## 2. 임상 맥락 정렬 및 보완 연구 탐색 (`clinical-context-bridge`)
1. **임상 현실 5대 점검**: ① 질환·감별 경계 및 Red Flags, ② 기준 CPG(GRADE/EtD/연령 경계), ③ MCID, ④ 이론틀 기반 일상 자가돌봄 여정, ⑤ 비의학(간호·보건) 연구자 기여 경계.
2. **FINER + Haynes 5S 점검**:
   - `Feasible`, `Interesting`, **`Novel`(출판 고찰뿐 아니라 PROSPERO·OSF 진행 중 고찰 중복 사전 확인)**, `Ethical`(IRB 면제·비식별 공개자료·저작권), `Relevant`.
   - `Haynes 5S` 위치(`Studies`~`Systems`)와 `EBN 5단계` 연결 명시.
3. **보완 연구 4대 게이트 (`GO / HOLD / DROP`)**:
   - ① 주축 연구 공백 보완 직결성 ② 임상·간호학적 설득력 ③ 공개 데이터·윤리 적합성 ④ 표준 보고지침 준수 하 실행 가능성.

## 3. 4역할 가상 실험실 위원회 (`virtual-lab-council`)
AI가 아래 네 관점으로 주요 연구 설계·판정·분석·결론 초안을 검토한다. 한 채팅에서는 관점마다 응답 구획을 둔다.
- **Role 1 — PI (연구 방향·일정·정합성)**: 기간·자원 내 완주 가능성, 주축·보완 연구 일정 비침범 여부 *(최종 결정권은 인간 연구자)*.
- **Role 2 — Clinical & Nursing Specialist (임상·간호 전문가)**: `domain_profile.md` 기준 Red Flags, CPG, MCID, 이론틀, 환자 안전·선호, 현지 접근성 검토.
- **Role 3 — Methodologist & Biostatistician (방법론·통계 전문가)**: JBI/PRISMA-ScR, Cochrane/PRISMA 2020(RoB 분기), STROBE, MIAME/MINSEQE, DOME/TRIPOD+AI 엄밀성 검토.
- **Role 4 — Adversarial Evidence Auditor (적대적 감사관 — Veto Gate)**:
  - 결론을 의도적으로 반박 시도(미확인 출처·정오, `미보고`→`0`, 개념 혼동, 동시보고→효과, 해외 연구에 현지 기준 역차별, 소표본 일반화/ML 과적합, PII/저작권 위반).
  - **최종 판정**: `PASS` / `PASS WITH REVISIONS` / **`HOLD` (채택 보류. 사유, 확인할 자료, 재검토 조건을 기록)**.

## 4. 프로토콜 변경 기록 & AI 사용 6개 팀 기록 항목 (`research-reproducibility-log`)
- **Amendment Log 필수 5요소**: ① 변경 전 기준 ② 변경 후 기준 ③ 적용 시점(날짜) ④ 변경 이유 ⑤ 당시까지 진행한 선별·추출 범위 및 기선별 문헌 소급 재적용 여부.
- **AI 사용 6개 팀 기록 항목 (프로젝트 내부 기록)**:
  1. 제품·모델·스킬 고정 버전 *(가능 시 영구 식별자, APA 7 소프트웨어 인용)*
  2. 사용 단계
  3. 프롬프트·스킬 전문 보관 위치
  4. 실행일·실행/검색 횟수 *(설정값 vs 실제 실행 구분)*
  5. 인간 검증자 및 검증 방식 *(원문 쪽수·표·그림 직접 대조)*
  6. AI 초안 vs 원문 대조 불일치 건수 및 해결 방법
- 이 기록 양식은 RAISE 및 Cochrane·Campbell·JBI·CEE 공동 입장문을 참고한다. 투고 시에는 학술지 정책을 확인하고, ICMJE 권고에 따라 투고 편지와 원고의 해당 항목에 AI 활용 방식을 공개한다.
- 과거 기록을 덮어쓰지 않고 **append-only**로 누적하며 실패·Null·`HOLD` 기록도 보존한다.

## 참고 자료

- [RAISE를 지지하는 Cochrane·Campbell·JBI·CEE 공동 입장문](https://doi.org/10.1186/s13750-025-00374-5)
- [ICMJE 저자의 AI 사용 권고](https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-authors.html)
