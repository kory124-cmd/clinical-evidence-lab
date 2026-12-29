---
name: virtual-lab-council
description: >-
  Convenes a four-role Virtual Lab review council (PI, Clinical & Nursing Specialist,
  Methodologist/Biostatistician, and Adversarial Evidence Auditor with veto power)
  to stress-test research questions, review protocols, CPG alignment designs, dry-lab
  statistical pipelines, or manuscript drafts. Use before freezing any protocol,
  study direction, analysis result, or final report.
---

# 네 관점의 연구 검토 (Virtual Lab Council)

AI가 주요 연구 설계·문헌 판정·분석·보고서 초안을 연구 방향, 임상·간호, 방법론·통계, 반대 근거의 네 관점으로 검토한다. 아래 상태는 연구 안건의 진행 상태를 나타낸다.

## 위원회 4역할
1. **PI (연구 방향 · 일정 · 정합성)**: 연구 범위가 기간·자원 내 완주 가능한가? 주축 연구와 보완 연구가 서로 일정을 침범하지 않는가? *(최종 결정권은 인간 연구자)*
2. **Clinical & Nursing Specialist (임상 · 간호 전문가)**: 현재 워크스페이스 `domain_profile.md` 기준으로 감별 경계·Red Flags·기준 CPG·MCID·간호 이론틀·현지 의료 접근성이 타당한가?
3. **Methodologist & Biostatistician (방법론 · 통계 전문가)**: JBI/PRISMA-ScR, Cochrane/PRISMA 2020(RoB 2/RoBANS/MMAT/AMSTAR 2), STROBE(복합표본 가중치), MIAME/MINSEQE(`limma`/BH-FDR), DOME/TRIPOD+AI 기준을 충족하는가?
4. **Adversarial Evidence Auditor (적대적 감사관 — Veto Gate)**: 결론을 의도적으로 반박 시도 — 미확인 출처·DOI, 정오 미확인, `미보고`→`0` 치환, 개념 혼동, 동시보고→효과 비약, 해외 연구에 현지 기준 역차별 적용, 데이터 누수, 소표본 과적합, PII/저작권 위반 적발.

## 실행 방식
- **경량 검토(단일 턴)**: 1~2쪽 분량 안건은 4역할 구획을 분리해 순차 검토 후 적대적 감사관이 판정.
- **심층 검토**: 사용 환경에 역할별 실행 기능이 있으면 결과를 관점별로 받아 종합한다. 단일 채팅에서는 관점별 응답을 명확히 구획한다.
- `scientific-literature` / `boost` 플러그인이 설치된 경우 문헌 대조 및 고강도 검증 루프에 적극 연동.

## 최종 판정 게이트
- **`PASS`**: 6 Core Laws 및 도메인 규칙 위반 없음 → 진행 허용.
- **`PASS WITH REVISIONS`**: 명시된 수정 조건 충족 시 진행 허용.
- **`HOLD`**: 현재 안건을 보류한다. 보류 사유, 확인할 원문이나 자료, 재검토 조건을 함께 기록한다.

심의 결과와 조건은 반드시 `research-reproducibility-log` 절차로 누적 기록한다.
