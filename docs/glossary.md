# [첨부자료] 핵심 연구·임상·AI 용어 해설 도표 (비전공자·심사위원용)

> 본 표는 공모전 본문과 `Clinical Evidence Lab` 하네스에 등장하는 의학·간호학·문헌고찰·데이터 과학·AI 윤리 용어를 **처음 보는 독자도 한 문장으로 이해할 수 있도록** 영역별로 정리한 첨부용 용어 사전입니다.

---

## 1. 하네스 · 가상 실험실 핵심 개념

| 용어 | 쉬운 한 줄 설명 | 본 프로젝트에서의 역할 |
|---|---|---|
| **하네스 (Harness)** | AI가 마음대로 답하지 못하도록 **규칙·절차·검증 게이트**로 감싸 통제하는 실행 틀 | 6대 헌법(`Instructions`) + 지식 프로토콜(`K1~K3`) + 적대적 거부권(`HOLD`)의 결합 구조 |
| **2계층 구조 (코어 + 도메인 팩)** | 모든 연구에 공통인 **방법론 코어**와 주제마다 바뀌는 **질환별 정보(`domain_profile.md`)**를 분리한 설계 | 코어를 1줄도 고치지 않고 이명 연구에서 제2형 당뇨병 연구로 즉시 확장 가능 |
| **적대적 거부권 (`[HOLD]`)** | 일부러 결론의 허점을 공격하는 검증 역할이 치명적 오류를 찾으면 **채택·진행을 강제 중단**하는 장치 | 출처 미확인, `미보고→0` 오독, 인과 비약, 분모 오류 발생 시 즉시 차단 |
| **3값 코딩 (`보고됨 / 명시적 없음 / 미보고`)** | 논문에 언급이 없는 것(**미보고**)과 실제로 기능이 없는 것(**명시적 없음**)을 구분해 기록하는 규칙 | 근거 없는 `0건` 집계와 해석 왜곡 방지 |
| **사실 / 해석 / 가설 3단 분리** | 확인된 객관 사실, 제한적 해석, 후속 검증 가설을 섞지 않고 세 구획으로 나누어 쓰는 원칙 | AI의 추론이 검증된 사실처럼 보이는 착시 차단 |

---

## 2. 문헌고찰 · 검색 · 보고 표준 (Evidence Synthesis)

| 약어 / 용어 | 풀네임 (원어) | 쉬운 한 줄 설명 | 적용 트랙 |
|---|---|---|---|
| **JBI** | Joanna Briggs Institute | 호주 기반 국제 근거합성 기관으로, **범위문헌고찰의 표준 방법론**을 제공 | 범위문헌고찰 전반 |
| **PRISMA-ScR** | PRISMA Extension for Scoping Reviews | 범위문헌고찰을 투명하게 보고하기 위한 **22개 항목 국제 체크리스트** | 범위문헌고찰 보고 |
| **PRISMA 2020** | Preferred Reporting Items for Systematic Reviews and Meta-Analyses (2020) | 체계적 문헌고찰 보고 표준 및 **문헌 선별 건수 검산용 2분지 흐름도** 규격 | 선별 흐름도·검산 |
| **PRISMA-S** | PRISMA for Searching | 문헌 검색 과정(DB·플랫폼·실행일·전체 검색식)을 재현 가능하게 보고하는 확장 지침 | 검색 로그 보고 |
| **PCC / PICOTS** | Population·Concept·Context / Population·Intervention·Comparator·Outcome·Timing·Setting | 연구 질문을 구조화해 포함·제외 기준을 정하는 틀 (**PCC**는 범위고찰, **PICOTS**는 효과고찰) | 질문·선정 기준 |
| **OSF / PROSPERO** | Open Science Framework / International Prospective Register of Systematic Reviews | 연구 시작 전 계획을 공개 등록해 **사후 기준 변경(표류)을 막는 국제 등록소** *(범위고찰은 OSF, 체계적 고찰은 PROSPERO)* | 사전등록 |
| **Known-Item Test** | 대표 논문 회수 검증 | 이미 알고 있는 핵심 논문이 내가 짠 검색식에서 실제로 검색되는지 확인하는 점검법 | 검색식 검증 |
| **PRESS** | Peer Review of Electronic Search Strategies | 사서·정보전문가가 검색식의 오류·누락을 동료 검토할 때 쓰는 표준 체크리스트 | 검색식 동료검토 |
| **FINER** | Feasible, Interesting, Novel, Ethical, Relevant | 연구 주제가 실행 가능하고 새롭고 윤리적이며 임상적 가치가 있는지 점검하는 5기준 | 보완 연구 선별 |
| **Haynes 5S** | Studies → Syntheses → Synopses → Summaries → Systems | 의학 근거가 1차 연구에서 임상 시스템으로 가공·종합되는 **5단계 피라미드** | 연구 위치 정렬 |
| **Amendment Log (5요소)** | 프로토콜 변경 이력 | 연구 중 기준을 바꿀 때 **변경 전·후·시점·이유·기존 선별 문헌 소급 적용 여부**를 남기는 기록 | 방법론 표류 방지 |

---

## 3. 임상 근거 · 질 평가 · 디지털 헬스 표준

| 약어 / 용어 | 풀네임 (원어) | 쉬운 한 줄 설명 | 핵심 의미 / 활용 |
|---|---|---|---|
| **GRADE / EtD** | Grading of Recommendations Assessment, Development and Evaluation / Evidence-to-Decision | **근거 확실성**(얼마나 믿을 수 있는가: 높음~매우 낮음)과 **권고 강도**(이익·위해·비용·환자 선호 종합)를 **분리** 평가하는 국제 기준 | 근거가 낮아도(Low) 조건부 권고(Grade B) 또는 강한 비권고(Grade D†)가 나올 수 있음을 정확히 해석 |
| **MCID** | Minimal Clinically Important Difference | 통계적으로 유의(`p<0.05`)한 것을 넘어 **환자가 일상에서 실제로 좋아졌다고 체감하는 최소 변화량** | 예: 이명장애지수(THI) 7–10점 감소 여부 확인 |
| **Red Flags** | 위험 신호 (의학적 감별 경계) | 자가관리 앱으로 버티면 안 되고 **반드시 의사 진료·영상 검사가 필요한 경고 증상** | 예: 이명의 박동성·비대칭 난청 / 당뇨의 중증 저혈당·케톤산증 |
| **RoB 2** | Risk of Bias 2 | **무작위배정시험(RCT)**의 비뚤림 위험(배정 은폐·눈가림·탈락 등 5영역)을 평가하는 코크란 도구 | 체계적 문헌고찰 확장 시 RCT 평가 |
| **RoBANS** | Risk of Bias Assessment tool for Non-randomized Studies | 국내에서 개발된 **비무작위 비교연구**(코호트·환자대조군 등)의 비뚤림 위험 8영역 평가 도구 | 체계적 문헌고찰 확장 시 관찰연구 평가 |
| **MMAT** | Mixed Methods Appraisal Tool | 질적·양적·혼합연구가 섞인 문헌을 평가하는 도구 (**총점 합산 금지**, 항목별 제시 원칙) | 혼합연구 질 평가 |
| **AMSTAR 2** | A MeaSurement Tool to Assess systematic Reviews 2 | 개별 논문이 아니라 **이미 출판된 체계적 문헌고찰 자체의 신뢰도**를 평가하는 16항목 도구 | 선행 고찰 평가 |
| **NICE ESF** | NICE Evidence Standards Framework (영국 국립보건임상연구원) | 디지털 헬스 기술을 위험도에 따라 **Tier A(시스템) / Tier B(일반 자가관리·정보) / Tier C(적극적 치료·디지털치료제)**로 나누어 근거 수준을 요구하는 틀 | 단순 기록 앱과 치료용 디지털치료제(DTx)를 층화해 공정 비교 |
| **WHO mERA** | mHealth Evidence Reporting and Assessment Checklist | 세계보건기구(WHO)가 만든 모바일 헬스 중재 보고 16항목(보안·프라이버시·비용·맥락 적합성 포함) | `D1`(프라이버시/보안)·`D6`(비용/접근성) 근거 |
| **APA Framework** | American Psychiatric Association App Evaluation Framework | 건강 앱을 **안전·프라이버시 → 근거 → 참여 → 임상 통합** 순으로 평가하며 **단일 총점 서열화를 금지**하는 틀 | `D1–D6` 비합산 원칙의 공식 근거 |

---

## 4. 공개 데이터 2차 분석 (Dry-Lab) · AI 윤리 표준

| 약어 / 용어 | 풀네임 (원어) | 쉬운 한 줄 설명 | 핵심 의미 / 활용 |
|---|---|---|---|
| **STROBE** | Strengthening the Reporting of Observational Studies in Epidemiology | 국민건강영양조사(KNHANES) 같은 **관찰·역학 연구**를 투명하게 보고하는 국제 지침 | 복합표본 가중치·교란변수 보정·단면 역인과 한계 명시 |
| **MIAME / MINSEQE** | Minimum Information About a Microarray / Next-generation Sequencing Experiment | 유전자 발현(마이크로어레이·RNA-seq) 공개 데이터를 **다른 연구자가 재현할 수 있게** 남기는 최소 정보 표준 | 소표본 오믹스 분석 시 플랫폼 적합 통계(`limma` 등)·다중검정보정(BH/FDR) 강제 |
| **DOME** | Data, Optimization, Model, Evaluation | 생명과학 분야 **지도학습 머신러닝(AI) 검증 체크리스트** | 데이터 누수(leakage) 차단 및 초소표본 과적합 방지 |
| **TRIPOD+AI** | Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis + AI | 의료 **진단·예후 AI 예측 모델**의 학습·검증·보정(calibration)을 투명하게 보고하는 국제 지침 | 소표본 단일 분할 ML의 과장된 정확도 보고 차단(`INFEASIBLE` 판정) |
| **2025 RAISE** | Responsible AI in Evidence Synthesis | 문헌고찰·근거합성에서 **책임 있는 AI 사용과 역할·검증 기록**을 안내하는 2025년 국제 지침 | AI 6대 재현성 공시표의 핵심 근거 |
| **ICMJE** | International Committee of Medical Journal Editors | 국제의학학술지편집인위원회 규정 — **AI는 저자가 될 수 없으며 투고 편지·원고에 사용 내역을 공시**해야 함 | 인간 연구자 주권 및 최종 책임 명시 |
