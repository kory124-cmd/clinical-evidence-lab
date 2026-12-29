# Clinical Evidence Lab

> **간호·임상 근거합성 연구를 위한 2계층 AI 근거 검증 하네스 (ChatGPT Edu 프로젝트 + 표준 마크다운 스킬 팩)**  
> 환각·과잉해석·방법론 표류를 차단하는 **공통 코어(규칙·프로토콜·적대적 거부권)**와 **주제별 도메인 팩(`domain_profile.md`)**을 분리해, ChatGPT Edu 프로젝트는 물론 표준 마크다운 스킬을 지원하는 다양한 AI 환경에서도 재현 가능하게 사용할 수 있도록 설계했습니다.

![Clinical Evidence Lab 작동 구조도](docs/architecture.png)

---

## 핵심 특징

1. **2계층 구조 (코어 수정 0줄 확장)**: 공통 검증 규칙(`Instructions` + `K1~K3`)과 질환·주제별 자료(`domain_profile.md`)를 분리해, 주제 파일 1개만 교체하면 다른 간호·임상 연구로 즉시 확장할 수 있습니다.
2. **결정론적 검증 게이트 (`[HOLD]` 거부권)**: 6축 근거 적합성 감사 → 보편 임상(`D1–D5`) vs 현지 맥락(`D6`) 분리 → 4역할 가상 위원회(PI · 임상간호 · 방법론/통계 · **적대적 감사관**)를 거쳐 미확인 출처·분모 오류·`미보고→0` 치환·MCID 누락·인과 비약을 자동 차단합니다.
3. **국제 공식 표준 정렬**: JBI Scoping Review, PRISMA-ScR / PRISMA 2020 / PRISMA-S, OSF / PROSPERO, GRADE / EtD, NICE ESF, WHO mERA, APA App Evaluation, STROBE, MIAME / MINSEQE, DOME / TRIPOD+AI, **2025 RAISE · ICMJE 6대 AI 투명성 공시**를 통합합니다.
4. **보안·윤리 가드레일**: 개인식별정보(PII) 기록 금지, 대학 도서관 유료 구독 원문 PDF의 무단 업로드·스크래핑 금지, 인간 연구자 원문 대조 최종 주권을 강제합니다.

---

## 저장소 구성

```text
clinical-evidence-lab/
├── README.md                              # 프로젝트 개요 및 3분 시작 가이드
├── LICENSE                                # MIT License
├── CITATION.cff                           # 학술 인용 메타데이터 (GitHub / Zenodo DOI 연동용)
├── docs/
│   ├── architecture.png                   # 비전공자용 2계층 작동 구조도
│   └── glossary.md                        # 핵심 연구·임상·AI 용어 27개 해설 도표
├── chatgpt-edu-pack/                      # [메인] ChatGPT Edu 프로젝트(Projects) 즉시 이식 패키지
│   ├── 01_project_instructions.md         # 프로젝트 지침 (2,160자, 복붙용)
│   ├── 02_before_after_test_prompts.md    # 동일 모델 Before vs After 비교 시연 프롬프트 3종
│   └── knowledge_files/
│       ├── K1_review_and_cpg_protocols.md # 문헌고찰 · 진료지침 격차 · Dry-Lab 규격
│       ├── K2_audit_council_and_logging.md# 6축 감사 · 4역할 위원회 · AI 6대 공시 절차
│       └── K3_templates_and_dryrun_example.md # 표준 출력 템플릿 5종 + 타 주제 예시
├── universal-skills/                      # 도구 중립 표준 마크다운 규칙(AGENTS.md) 및 스킬 7종
└── examples/
    └── diabetes-self-management-dryrun/   # 코어 0줄 수정 일반화 검증 예시 (제2형 당뇨병 관리 앱)
```

---

## 3분 시작 가이드

### A. ChatGPT Edu 프로젝트(Projects)에서 쓰기 (권장)
1. ChatGPT Edu 좌측 사이드바에서 **`프로젝트(Projects)` → `새 프로젝트`** 생성 (예: `Clinical Evidence Lab`, 프로젝트 전용 메모리 권장).
2. **`지침(Instructions)`**에 [`chatgpt-edu-pack/01_project_instructions.md`](chatgpt-edu-pack/01_project_instructions.md)의 지침 블록을 붙여넣습니다.
3. **`파일(Files)` 또는 `소스 폴더`**에 [`chatgpt-edu-pack/knowledge_files/`](chatgpt-edu-pack/knowledge_files/)의 `K1`, `K2`, `K3` 파일 3개를 업로드합니다.
4. 새 채팅을 열어 *"새 연구 주제의 도메인 팩(`domain_profile.md`)을 초기화해 줘"*라고 입력하거나 [`02_before_after_test_prompts.md`](chatgpt-edu-pack/02_before_after_test_prompts.md)로 동일 모델 Before/After 차이를 검증합니다.

### B. 표준 마크다운 스킬(`universal-skills/`)로 확장하기
- `universal-skills/rules/AGENTS.md`와 `universal-skills/skills/`(7종 + 템플릿 5종)는 특정 플랫폼에 종속되지 않는 표준 마크다운 규격으로 작성되어 있어, 에이전트형 AI 도구나 팀 연구 저장소에서도 그대로 재사용할 수 있습니다.

---

## 용어 해설 & 인용
- 처음 보는 연구·임상·AI 용어(`STROBE`, `MIAME/MINSEQE`, `DOME`, `TRIPOD+AI`, `MCID`, `GRADE/EtD`, `2025 RAISE` 등)는 [`docs/glossary.md`](docs/glossary.md) 도표를 참고하세요.
- 본 하네스를 연구에 활용한 경우, 2025 RAISE 및 ICMJE 기준에 따라 사용 버전·단계·인간 검증 내역을 명시하고 [`CITATION.cff`](CITATION.cff) 형식으로 인용해 주세요.

> **면책 고지**: 본 저장소의 모든 규칙·템플릿·예시는 연구 및 학습 보조 목적이며, 개별 환자의 의학적 진단이나 치료를 대체하지 않습니다.
