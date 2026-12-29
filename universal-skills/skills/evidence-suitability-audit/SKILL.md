---
name: evidence-suitability-audit
description: >-
  Audits any scientific paper, clinical practice guideline, public dataset, or research
  claim across six evidence-suitability axes (source verifiability, evidence hierarchy/
  GRADE, clinical directness & MCID, construct/methodological validity, claim-to-evidence
  boundary, and adoption verdict). Use whenever deciding whether evidence is fit for
  inclusion, citation, or secondary analysis.
---

# Evidence Suitability Audit (6축 근거 적합성 감사)

논문, 임상진료지침, 공개 데이터셋, 또는 연구 주장이 현재 연구 질문에 **근거로서 적합한지** 6개 축으로 감사하고 표준 카드(`evidence_audit_card.md`)로 판정한다.

`ADOPT` 계열은 해당 출처나 주장의 사용 범위를 표시한다. 연구 안건의 진행 상태는 네 관점 검토에서 별도로 판단한다.

## 사전 확인
- `scientific-literature` 등 문헌 검증 플러그인이 활성화되어 있다면 PubMed/Europe PMC/OpenAlex/ClinicalTrials를 우선 조회해 DOI/PMID·표본수·설계를 1차 원문과 대조한다.
- 확인 불가능한 항목은 절대 추측하지 않고 `[미확인 — 원문 대조 필요]`로 남긴다.

## 6축 감사 절차
1. **출처 검증 가능성 (Source Verifiability)**: 1차 원문(DOI/PMID/Accession) 직접 대조 완료 여부, 핵심 수치의 쪽수·표·그림·행·열 위치 확보 여부, Accepted Article 등 교정 전 원고 내 정오·인용번호 불일치 여부 점검.
2. **근거 위계 및 확실성 (Evidence Level & GRADE)**: 프로젝트의 연구 유형 코드(`L1–L6`)를 기록하고 질문과의 직접성을 별도로 검토한다. 해당 시 **결과별 GRADE 근거 확실성**, **권고 방향·강도**, **EtD 판단 근거**를 각각 기록한다.
3. **임상적 직접성 및 맥락 적합성 (Clinical Directness)**: 대상자·질환 아형(원발성 vs 이차성/동반질환)·연령 경계 일치성, 현지 의료체계(보험·접근성·환자 선호) 적용성, **MCID** 또는 환자 중심 결과 보고 여부 점검.
4. **개념 타당도 및 방법론적 엄밀성 (Construct & Methodological Validity)**: 측정 도구가 주장하는 개념(증상 vs 수행 vs 자기효능감 vs 사용량)을 실제로 재는지, 표본 수(배정 vs 분석 인원)·교란변수·다중검정보정·데이터 누수·선택 편향 여부 점검.
5. **주장–근거 경계 준수 (Claim-to-Evidence Fit)**: 상관→인과, 동시 보고→효과 입증, `근거 부족`→`효과 없음`, `미보고`→`0/없음`, 소표본 탐색→전국/임상 일반화 비약 여부 점검.
6. **최종 채택 판정 (Adoption Verdict)**:
   - **`ADOPT`**: 핵심 근거 채택 (등급·조건 병기)
   - **`ADOPT WITH CAVEAT`**: 제한 조건(Low certainty, 연령 차이, 단일기관 표본 등) 본문 명시 조건부 채택
   - **`BACKGROUND ONLY`**: 서론·맥락 참고 전용 (핵심 집계 불가)
   - **`REJECT`**: 출처 불명·심각한 방법론 결함·근거 부적합으로 배제

## 출력 검증
- `사실 / 해석 / 가설` 3구획 분리 및 `허용되는 주장` vs `절대 금지되는 주장` 명시를 확인한다.
