# ChatGPT Edu 프로젝트 한 번에 세팅하기 (3분 가이드)

별도의 프로그램 설치나 학내 관리자 승인 없이, **지침 1개 붙여넣기 + 파일 4개 업로드**만으로 `Clinical Evidence Lab`을 그대로 재현할 수 있습니다.

> **왜 플러그인 배포 대신 이 방식을 쓰나요?**
> - **ChatGPT Edu 사용자(비전공 연구자·심사위원)**: 관리자 승인 장벽 없이 3분 만에 학내 보안 환경 안에서 재현 가능
> - **코딩·에이전트 사용자**: 같은 저장소의 `universal-skills/` 패키지에 `validator.py`가 포함되어 있어 스킬로 바로 실행 가능
> - **전용 플러그인 배포**: 학내 워크스페이스 정책에 맞춰 후속 확장 로드맵으로 관리

---

## 준비할 파일 4개

| 순서 | 파일 경로 | 역할 |
|---|---|---|
| 1 | `chatgpt-edu-pack/knowledge_files/K1_review_and_cpg_protocols.md` | 문헌고찰(JBI·PRISMA-ScR) 및 진료지침 대조 절차 |
| 2 | `chatgpt-edu-pack/knowledge_files/K2_audit_council_and_logging.md` | 6개 항목 점검 · AI 네 관점 검토 · `[HOLD]` · AI 사용 기록 양식 |
| 3 | `chatgpt-edu-pack/knowledge_files/K3_templates_and_dryrun_example.md` | 질환별 설정 초안(`domain_profile.md`) 양식 및 적용 예시 |
| 4 | `chatgpt-edu-pack/validator.py` | **결정론적 검산 스크립트** (PRISMA 산술 · `미보고`/`0` 혼용 · DOI/PMID 추출 · AI 기록 6항목 검사) |

---

## 3단계 세팅 절차

### 1단계. 프로젝트 만들기 & 지침 붙여넣기
1. ChatGPT Edu 왼쪽 사이드바에서 **프로젝트(Projects) → 새 프로젝트**를 클릭합니다.
2. 프로젝트 이름을 **`Clinical Evidence Lab`**으로 지정합니다.
3. 프로젝트 설정의 **지침(Instructions)** 칸에 `chatgpt-edu-pack/01_project_instructions.md`의 본문을 그대로 붙여넣고 저장합니다.

### 2단계. 파일 4개 한 번에 업로드하기
- **사용 가능한 소스(파일 추가)**에 위 표의 **4개 파일(`K1`, `K2`, `K3`, `validator.py`)**을 한 번에 업로드합니다.
- *참고*: ChatGPT Edu 안내에 따라 프로젝트 지침과 업로드 소스는 **클라우드 채팅**에서 적용됩니다.

### 3단계. 첫 검증 실행하기 (비교 시연 또는 내 연구)
프로젝트 안의 **새 클라우드 채팅**을 열고 아래 중 하나를 붙여넣으세요.

- **① 과잉 결론 점검 체험** (`02_before_after_test_prompts.md` 시연 1·2)
- **② 새 연구 주제 설정 초안 생성** (웹 워크벤치의 *새 연구 프롬프트 생성기* 활용 가능)
- **③ `validator.py` 검산 실행 요청** (ChatGPT Edu 내부 코드 실행기 사용):
  ```text
  업로드한 validator.py를 실행해서 아래 PRISMA 선별 건수의 산술이 맞는지 검산해 줘.
  identified=120, duplicates=30, screened=90, excluded_title_abstract=65,
  sought=25, not_retrieved=2, assessed=23, excluded_fulltext=13,
  included_reports=10, included_studies=8
  ```

---

## 웹 워크벤치 함께 쓰기 (DOI 실존 검증 · `[HOLD]` 해제 보드)

ChatGPT Edu가 생성한 답변은 **웹 워크벤치(`docs/index.html` 또는 GitHub Pages 링크)**에 붙여넣어 마무리합니다.
- **PubMed · CrossRef 공개 API**로 DOI·PMID가 실제 존재하는 논문인지 브라우저에서 바로 확인
- **`[HOLD]` 항목별 연구자 원문 대조**(확인 쪽수·날짜·판정) 체크 후 보고서(`.md` / `.json`)로 저장
- **서버 비용·로그인 0원** (모든 입력값은 사용자 브라우저 안에서만 처리)
