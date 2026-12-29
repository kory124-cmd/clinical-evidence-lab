---
name: cpg-intervention-gap
description: >-
  Maps clinical interventions or digital health apps identified in a literature review
  against national and international Clinical Practice Guidelines (CPGs) using deductive
  basic qualitative content analysis (Pollock 2023), APA non-composite principles, NICE
  ESF tiering (Tier A/B/C), and WHO mERA concepts, separating universal clinical alignment
  from local healthcare transferability. Use when designing or auditing a guideline-to-
  intervention gap study.
---

# CPG–Intervention Alignment & Gap Protocol (진료지침–중재 격차 분석)

문헌에 보고된 앱 기능과 중재가 기준 임상진료지침(CPG)의 어떤 권고에 대응하는지 근거 위치와 함께 기록한다.

## 사전 요건
1. 대상 기준 진료지침(국내·국제)에 대해 먼저 `evidence-suitability-audit` 6축 감사를 완료한다(근거 확실성, 권고 방향·강도, EtD 판단 근거, 대상 연령 경계, 원문 정오 여부 확인).
2. 현재 워크스페이스의 `domain_profile.md`에서 질환별 Red Flags, 핵심 권고, MCID, 이론틀을 불러온다.

## 표준 6영역 매핑 프레임워크 (`D1–D5` 보편 임상 + `D6` 현지 이식성)
> 해외 연구를 현지 제도(보험·언어) 기준으로 부당 감점하지 않도록 **보편 임상 정합성(`D1–D5`)**과 **현지 맥락 이식성(`D6`)**을 반드시 분리 제시한다.

| 영역 | 구분 | 평가 초점 | 표준 근거 |
|---|---|---|---|
| **D1** | 보편 임상 | **안전 · 프라이버시 · Red Flags · HCP 참여** | 도메인 CPG 안전 권고, **WHO mERA(Agarwal 2016)**, **APA Framework(Henson 2019; Lagan 2021)** |
| **D2** | 보편 임상 | **지침 정합 중재 내용** | 도메인 CPG 권고 중재 포함 여부 및 비권고(Strong Against) 주장 부재 |
| **D3** | 보편 임상 | **현실적 기대 설정 및 환자 교육** | 치료 목표(완치 오해 교정)·한계·안전 사용 안내 |
| **D4** | 보편 임상 | **이론 기반 자가돌봄/행동 지원 정렬** | 도메인 팩 지정 간호·행동 이론틀 매핑(중복 분류 허용 + 근거 문장) |
| **D5** | 보편 임상 | **임상적 의미(MCID) 및 결과 개념 분리** | 타당도 검증 도구 원형 사용, MCID/반응률 보고, 증상·수행·자기효능감·사용량 분리 |
| **D6** | **현지 맥락** | **형평성 · 리터러시 · 현지 적용 가능성** | 비용·보험급여·고령층/취약군 접근성·언어/문화적 적합성 |

## 기술적 층화 및 코딩 규칙

항목별로 지침의 권고 문구와 위치, 앱 연구의 보고 내용과 위치, 판단 근거를 적는다.
1. **NICE ESF 층화 (`nice.org.uk`)**: 디지털 중재인 경우 **`Tier A`(시스템) / `Tier B`(이해·소통·일반 자가관리) / `Tier C`(적극적 치료·진단·모니터링/DTx·SaMD)**를 병기해 근거 요구 수준 차이를 구분한다.
2. **연역적 기본 질적 내용분석 & 비합산 원칙**:
   - Pollock et al. (2023, `doi:10.11124/JBIES-22-00123`)의 연역적 기본 질적 내용분석과 **APA App Evaluation Framework**(`doi:10.1016/S2589-7500(19)30013-5`; `doi:10.1176/appi.ps.202000663`)에 따라 **총점 합산·서열화를 금지**한다.
   - 문헌 기반 매핑에서는 실제 앱 조작 도구인 **MARS**(Stoyanov 2015)를 억지로 적용하지 않고, 실사용 앱 감사(별도 트랙)와 경계를 구분한다.
3. **자료 보고와 지침 정합성 기록**:
   - 보고 상태(`보고됨` / `명시적으로 없음` / `미보고`)와 정합성(`충족` / `부분 충족` / `미충족` / `판별 불가`)을 각각 기록하고 원문 쪽수·표·행·열을 남긴다. 판단에 필요한 내용이 미보고라면 정합성은 `판별 불가`로 둔다.
   - 3편 시범 보정(**≥75% 일치율** 목표) 후 본 코딩 진행.
   - RoB(질) 평가나 효과 인과 비교로 오독되지 않도록 기술통계(`n (%)`, 교차표)로만 보고한다.
