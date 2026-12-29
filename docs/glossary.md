# 연구·임상·AI 용어집

README와 시연에 나오는 표현을 먼저 설명하고, 검색·보고·분석 표준의 약어를 이어서 정리합니다.

## 1. 처음 읽을 때 만나는 용어

| 용어 | 쉬운 설명 | 이 프로젝트에서의 예 |
|---|---|---|
| 공통 규칙과 주제 프로필 | 여러 연구에서 재사용하는 검토 절차와 주제별 연구 정보를 각각 담는 방식 | 이명과 당뇨병에 같은 검토표를 쓰고, 각 프로필에 다른 진료지침과 측정도구를 기록 |
| 검토 지침 묶음 (harness) | AI가 참고할 연구 지침, 작업 절차, 출력 양식 | 프로젝트 지침과 K1–K3 파일 |
| 보류 (`[HOLD]`) | 확인할 문제가 남아 현재 주장이나 안건의 채택을 미루라는 표시 | 분모가 확인될 때까지 백분율 인용을 보류 |
| 미보고 | 살펴본 자료에서 해당 항목에 대한 설명을 찾지 못한 상태 | 논문에 알림 기능 설명이 없으면 ‘미보고’로 기록 |
| 명시적으로 없음 | 자료가 해당 기능이나 항목이 없었다고 직접 밝힌 상태 | 논문이 알림 기능을 제공하지 않았다고 밝힌 경우 |
| 사실·해석·가설 | 자료에서 확인한 내용, 그 내용에 대한 판단, 추가 검증할 가능성 | 점수 감소가 보고됨 / 특정 기능의 효과를 따로 판단하기 어려움 / 후속 비교연구에서 검증 가능 |
| 근거 확실성과 권고 강도 | 결과에 대한 확신의 정도와 지침이 제안하는 행동의 강도 | 원문에서 각 항목을 독립적으로 기록 |
| MCID (최소 임상적으로 중요한 차이) | 특정 대상·측정도구·맥락에서 중요하다고 보는 최소 차이의 추정치 | 점수 변화가 환자에게 의미 있는지 해석할 때 기준의 원출처와 적용 조건 확인 |

## 2. 문헌고찰 · 검색 · 보고 표준 (Evidence Synthesis)

| 약어 / 용어 | 풀네임 (원어) | 쉬운 한 줄 설명 | 적용 트랙 |
|---|---|---|---|
| **JBI** | Joanna Briggs Institute | 호주 기반 국제 근거합성 기관으로, **범위문헌고찰의 표준 방법론**을 제공 | 범위문헌고찰 전반 |
| **PRISMA-ScR** | PRISMA Extension for Scoping Reviews | 범위문헌고찰을 투명하게 보고하기 위한 필수 20개와 선택 2개 항목을 담은 보고 체크리스트 | 범위문헌고찰 보고 |
| **PRISMA 2020** | Preferred Reporting Items for Systematic Reviews and Meta-Analyses (2020) | 체계적 문헌고찰 보고 표준 및 **문헌 선별 건수 검산용 2분지 흐름도** 규격 | 선별 흐름도·검산 |
| **PRISMA-S** | PRISMA for Searching | 문헌 검색 과정(DB·플랫폼·실행일·전체 검색식)을 재현 가능하게 보고하는 확장 지침 | 검색 로그 보고 |
| **PCC / PICOTS** | Population·Concept·Context / Population·Intervention·Comparator·Outcome·Timing·Setting | 연구 질문을 구조화해 포함·제외 기준을 정하는 틀 (**PCC**는 범위고찰, **PICOTS**는 효과고찰) | 질문·선정 기준 |
| **OSF / PROSPERO** | Open Science Framework / International Prospective Register of Systematic Reviews | 연구 시작 전 계획을 공개 등록해 계획과 등록 시점을 남기는 등록 경로 (등록 대상과 절차는 각 서비스에서 확인) | 사전등록 |
| **Known-Item Test** | 대표 논문 회수 검증 | 이미 알고 있는 핵심 논문이 내가 짠 검색식에서 실제로 검색되는지 확인하는 점검법 | 검색식 검증 |
| **PRESS** | Peer Review of Electronic Search Strategies | 사서·정보전문가가 검색식의 오류·누락을 동료 검토할 때 쓰는 표준 체크리스트 | 검색식 동료검토 |
| **FINER** | Feasible, Interesting, Novel, Ethical, Relevant | 연구 주제가 실행 가능하고 새롭고 윤리적이며 임상적 가치가 있는지 점검하는 5기준 | 보완 연구 선별 |
| **Haynes 5S** | Studies → Syntheses → Synopses → Summaries → Systems | 의학 근거가 1차 연구에서 임상 시스템으로 가공·종합되는 **5단계 피라미드** | 연구 위치 정렬 |
| **Amendment Log (5요소)** | 프로토콜 변경 이력 | 연구 중 기준을 바꿀 때 **변경 전·후·시점·이유·기존 선별 문헌 소급 적용 여부**를 남기는 기록 | 방법론 표류 방지 |

---

## 3. 임상 근거 · 질 평가 · 디지털 헬스 표준

| 약어 / 용어 | 풀네임 (원어) | 쉬운 한 줄 설명 | 핵심 의미 / 활용 |
|---|---|---|---|
| **GRADE / EtD** | Grading of Recommendations Assessment, Development and Evaluation / Evidence-to-Decision | GRADE는 결과별 근거 확실성과 권고의 강도·방향을 명시하고, EtD는 이익·위해·환자 선호·자원 등 판단 이유를 정리하는 틀 | 지침 원문에 있는 등급 표기와 판단 근거를 따로 기록 |
| **Red flags** | 임상적 위험 신호 | 별도의 임상 평가가 필요한지 판단할 때 살피는 증상이나 소견 | 해당 주제의 진료지침에서 위험 신호와 권고 대응을 원문 대조 |
| **RoB 2** | Risk of Bias 2 | **무작위배정시험(RCT)**의 비뚤림 위험(배정 은폐·눈가림·탈락 등 5영역)을 평가하는 코크란 도구 | 체계적 문헌고찰 확장 시 RCT 평가 |
| **RoBANS** | Risk of Bias Assessment tool for Non-randomized Studies | 국내에서 개발된 **비무작위 연구**의 비뚤림 위험을 평가하는 도구 (버전에 따라 평가 영역 확인) | 체계적 문헌고찰 확장 시 관찰연구 평가 |
| **MMAT** | Mixed Methods Appraisal Tool | 질적·양적·혼합연구가 섞인 문헌을 평가하는 도구 (**총점 합산 금지**, 항목별 제시 원칙) | 혼합연구 질 평가 |
| **AMSTAR 2** | A MeaSurement Tool to Assess systematic Reviews 2 | 개별 논문이 아니라 **이미 출판된 체계적 문헌고찰 자체의 신뢰도**를 평가하는 16항목 도구 | 선행 고찰 평가 |
| **NICE ESF** | NICE Evidence Standards Framework (영국 국립보건임상연구원) | 디지털 헬스 기술을 기술의 목적과 기능에 따라 요구되는 근거를 확인하는 틀 | 단순 기록 앱과 치료용 디지털치료제(DTx)를 층화해 공정 비교 |
| **WHO mERA** | mHealth Evidence Reporting and Assessment Checklist | 세계보건기구(WHO)가 만든 모바일 헬스 중재 보고 16항목(보안·프라이버시·비용·맥락 적합성 포함) | `D1`(프라이버시/보안)·`D6`(비용/접근성) 근거 |
| **APA Framework** | American Psychiatric Association App Evaluation Framework | 안전·프라이버시, 임상적 근거, 사용 편의성, 진료 목표 등 여러 관점에서 앱을 살피는 틀 | 앱을 영역별로 검토할 때 참고 |

---

## 4. 공개 데이터 2차 분석 (Dry-Lab) · AI 윤리 표준

| 약어 / 용어 | 풀네임 (원어) | 쉬운 한 줄 설명 | 핵심 의미 / 활용 |
|---|---|---|---|
| **STROBE** | Strengthening the Reporting of Observational Studies in Epidemiology | 국민건강영양조사(KNHANES) 같은 **관찰·역학 연구**를 투명하게 보고하는 국제 지침 | 복합표본 가중치·교란변수 보정·단면 역인과 한계 명시 |
| **MIAME / MINSEQE** | Minimum Information About a Microarray / Next-generation Sequencing Experiment | 유전자 발현(마이크로어레이·RNA-seq) 공개 데이터를 **다른 연구자가 재현할 수 있게** 남기는 최소 정보 표준 | 오믹스 데이터의 실험·측정·처리 정보 기록 |
| **DOME** | Data, Optimization, Model, Evaluation | 생명과학 분야 **지도학습 머신러닝(AI) 검증 체크리스트** | 데이터 누수(leakage) 차단 및 초소표본 과적합 방지 |
| **TRIPOD+AI** | Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis + AI | 의료 **진단·예후 AI 예측 모델**의 학습·검증·보정(calibration)을 투명하게 보고하는 국제 지침 | 소표본 단일 분할 ML의 과장된 정확도 보고 차단(`INFEASIBLE` 판정) |
| **2025 RAISE** | Responsible use of AI in evidence SynthEsis | 문헌고찰·근거합성에서 **책임 있는 AI 사용과 역할·검증 기록**을 안내하는 2025년 국제 지침 | 프로젝트의 AI 사용 기록 양식을 설계할 때 참고 |
| **ICMJE** | International Committee of Medical Journal Editors | 국제의학학술지편집인위원회 규정 — **AI는 저자가 될 수 없으며 투고 편지·원고에 사용 내역을 공시**해야 함 | 인간 연구자 주권 및 최종 책임 명시 |
