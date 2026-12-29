---
name: evidence-review-protocol
description: >-
  Executes JBI Scoping Review (PRISMA-ScR) and Systematic Review (Cochrane/PRISMA
  2020) workflows using the active workspace's domain_profile.md. Covers PCC/PICOTS,
  OSF/PROSPERO registration, JBI three-step search, Known-Item Test, PRESS/PRISMA-S,
  PRISMA 2020 5-unit flow reconciliation, >=75% calibration, allocated vs analyzed N
  extraction, and study-design-matched RoB branching (RoB 2, RoBANS, MMAT, AMSTAR 2).
  Use when planning, auditing, or executing any literature review.
---

# Evidence Review Protocol (범위문헌고찰 · 체계적 문헌고찰 통합 런북)

현재 워크스페이스의 `domain_profile.md`(또는 확정 프로토콜 앵커)를 읽어 **고찰 유형(`Scoping Review` vs `Systematic Review`)**에 맞게 아래 4단계를 실행한다.

## Phase 1. 범위 고정 · 사전등록 · JBI 3단계 검색 전략
1. **질문 구조화**:
   - 범위문헌고찰 → **PCC** (Population, Concept, Context)
   - 중재 효과 체계적 문헌고찰 → **PICOTS** (비교군 명시 필수; 결과 미보고만으로 연구 제외 금지 — Cochrane Ch. 3)
   - **FINER** 점검(특히 `Novel`: 출판 고찰뿐 아니라 **PROSPERO · OSF** 진행 중 고찰 중복 확인)
2. **공식 사전등록 절차**:
   - **범위문헌고찰**: PROSPERO 미수용 → **OSF Registries (`osf.io/registries`)**의 **`Generalized Systematic Review Registration`** 권장(`Open-Ended`는 독립 PDF 업로드 전용). 진행 단계 공개, 엠바고(최대 4년), 동결 후 영구 DOI를 PRISMA-ScR Item 5에 기록.
   - **체계적 문헌고찰**: **PROSPERO** 등록(PRISMA-P 2015 초안 기준) + 변경 시 Amendment Log 5요소 기록.
3. **JBI 3단계 검색 전략**:
   - **Step 1**: 최소 2개 핵심 DB 예비 검색 → 제목·초록 텍스트어와 통제어휘(MeSH/Emtree/CINAHL Subject Headings) 분석.
   - **Step 2**: 확정 검색식으로 도메인 팩 지정 전체 DB 검색 → PRISMA-ScR Item 8 / PRISMA-S 기준 재현 가능한 전체 구문·실행일·플랫폼·건수·내보내기 기록 보관.
   - **Step 3**: 포함 문헌·선행 고찰의 후방/전방 인용 추적(참고문헌 수기 탐색 등).
4. **검색식 실무 검증 게이트 4종 (실행 전 필수)**:
   - **Known-Item Test**: 이미 아는 대표 논문이 실제 DB에서 회수되는지 확인(누락 시 DB 수록 여부 → 개념 블록별 단독 실행으로 원인 진단).
   - **공식 시소러스·번역 검증**: AI 제안 표제어의 실존·단/복수·도입 연도를 공식 시소러스에서 확인하고 PubMed `Search Details`(ATM·구문 경고) 점검.
   - **플랫폼별 구문 분리**: DB 간 그대로 복사 금지(PubMed `[tiab]`/`[mh]`, Ovid `.ti,ab.`/`exp Heading/`, Embase `:ti,ab`/`'heading'/exp`, Cochrane `:ti,ab,kw`, CINAHL `TI, AB`/`MH`, 절단·근접연산자 확인).
   - **PRESS 체크리스트** 사서·정보전문가 동료검토 및 **PRISMA-S** 기록.

## Phase 2. 2인 독립 선별 · PRISMA 흐름도의 기록·보고서·연구 수 검산
1. **시범 보정(Calibration)**: 무작위 20~30편 공동 적용 후 **JBI 권고 일치율 ≥75%** 도달 시 본 선별 진행.
2. **독립 선별 & 표준 제외 코드**: 1차(제목·초록)에서 둘 중 1명이라도 포함 가능 시 원문으로 상향. 2차(원문) 제외 시 도메인 팩의 표준 제외 코드 부여, 불일치 합의·제3검토자 결정 기록.
3. **PRISMA 2020 2분지 흐름도 집계 및 검산**:
   - *DB/레지스터 검색*과 *기타 방법(인용 추적 등)*을 두 분지로 분리한다.
   - **`식별 기록(records identified)` → `중복 제거` → `선별 기록(records screened)` → `확보 대상 보고서(reports sought)` → `미확보 보고서(not retrieved)` → `적격성 평가 보고서(reports assessed)` → `최종 포함 연구(studies) / 보고서(reports)`**를 구분하고 단계별 뺄셈 검산을 첫날부터 감사 로그와 맞춘다.

## Phase 3. 예비 추출 · 정밀 자료추출 · 질 평가 분기
1. **예비 추출(3편) + 필요 시 외부 전문가 자문**: 반복 수정 사유를 `decision_log`에 기록.
2. **표본수 분리 · 3값 코딩 · 정밀 원문 위치**:
   - 표본수는 **`배정 인원(allocated N)`**과 **`결과·시점별 실제 분석 인원(analyzed N)`**을 분리 추출(탈락 사유는 원문 명시 시만 기록).
   - 모든 항목은 **`보고됨` / `명시적으로 없음` / `미보고`** 3값으로 코딩하고 **쪽수(p.) + 표/그림 번호 + 행·열 + 측정 시점**을 남기며 기존 값을 덮어쓰지 않는다.
3. **고찰 유형별 질 평가 분기**:
   - **범위문헌고찰**: 고찰 질문과 프로토콜에 따라 포함 자료의 비판적 평가 실시 여부를 정한다. 실시했다면 방법·근거와 결과를 보고한다(PRISMA-ScR 항목 12, 16). 미실시 시 프로토콜과 보고서에 적용 범위와 해석 한계를 설명한다.
   - **체계적 문헌고찰**: 설계별 독립 2인 평가 — `RCT → RoB 2`, `비무작위 비교 → RoBANS`, `혼합/질적/기술 → MMAT(총점 금지, 항목별 제시)`, `기존 SR → AMSTAR 2`. 신호등 그림·누적 막대와 서술을 함께 제시.

## Phase 4. 종합 · 보고 검증
1. 집계 단위(`연구 단위` vs `중재/앱 단위`) 명시 및 동일 연구 복수 논문 중복 집계 금지.
2. 범위문헌고찰은 **연역적 기본 질적 내용분석(Pollock et al., 2023, `doi:10.11124/JBIES-22-00123`)**과 기술통계·교차표(비인과)로 보고; 체계적 문헌고찰은 효과 추정치·95% CI·정확한 P값·MCID·GRADE를 함께 보고.
3. 최종 보고 전 `virtual-lab-council`의 `Adversarial Evidence Auditor` 통과 필수.
