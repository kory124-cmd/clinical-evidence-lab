# Clinical Evidence Lab

**보고서에 쓰려는 결론을 논문이 뒷받침하는지 점검하는 ChatGPT Edu 프로젝트입니다.** 간호·보건 연구에서 논문 요약이나 결론 초안을 넣으면, AI가 확인할 출처와 해석상의 문제를 짚고 수정 문장을 제안하도록 설계했습니다. 연구자가 원문을 대조하고 최종 문장을 확정합니다.

## 무엇을 점검하나요?

이명 관리 앱을 다룬 연구 10편을 검토했다고 가정합니다. 증상 기록 기능이 있는 앱을 다룬 7편 중 6편이 이명 불편 점수의 통계적으로 유의한 감소를 보고했습니다. 나머지 연구 3편의 본문에는 알림 기능이 언급되지 않았습니다.

| 초안의 판단 | 검토 후 문장 예시 |
|---|---|
| 증상 기록 기능이 이명을 개선하는 효과가 입증됐다. | 증상 기록 기능이 있는 앱을 다룬 7편 중 6편이 이명 불편 점수의 유의한 감소를 보고했다. 기록 기능 자체의 효과를 판단하려면 그 기능을 따로 평가한 근거가 필요하다. |
| 나머지 연구 3편의 앱에는 알림 기능이 없었다. | 해당 연구 3편의 본문에는 알림 기능이 보고되지 않아 ‘미보고’로 기록했다. |

위 표는 검토 방식을 설명하기 위한 가상 예시입니다. 같은 결론 초안을 일반 채팅과 프로젝트 채팅에 넣는 비교 방법과 응답에서 확인할 기준을 시연 문서에 정리했습니다. [시연 2. 이명 앱 결론 검토](chatgpt-edu-pack/02_before_after_test_prompts.md#시연-2-앱-기능과-점수-변화-알림-미보고를-어떻게-서술하나)

## ChatGPT Edu를 어떻게 활용했나요?

프로젝트에 검토 지침과 문헌고찰 절차, 연구 기록 양식을 넣어 여러 초안에 같은 기준을 적용하도록 구성했습니다. 근거를 더 확인해야 할 때는 **보류(`[HOLD]`)**를 표시하고, 어떤 원문을 확인해야 하는지와 채택을 다시 검토할 조건을 적도록 했습니다.

**공통 검토 규칙**에는 출처, 집계 단위, 결론의 범위를 확인하는 기준을 담았습니다. **주제 프로필**에는 연구 대상, 선정 기준, 진료지침, 결과 측정도구를 담습니다. 제2형 당뇨병 앱 예시는 같은 양식에 다른 연구 주제를 담는 방법과 실제 연구에서 추가 확인할 항목을 보여줍니다. [제2형 당뇨병 앱 적용 예시](examples/diabetes-self-management-dryrun/generalization_verification_report.md)

![공통 검토 규칙과 주제 프로필, 연구 초안을 바탕으로 AI가 검토 의견을 제안하고 연구자가 원문을 확인하는 과정](docs/architecture.png)

## 직접 확인하려면

1. ChatGPT Edu에서 **새 프로젝트**를 만듭니다.
2. 복사용 블록을 **프로젝트 지침**에 붙여넣습니다. [프로젝트 설정 가이드](chatgpt-edu-pack/01_project_instructions.md)
3. `K1`, `K2`, `K3`와 검산 스크립트 `validator.py`를 프로젝트에 한 번에 업로드합니다. [3분 원스톱 세팅 가이드](chatgpt-edu-pack/00_quick_setup_guide.md) · [업로드할 파일](chatgpt-edu-pack/knowledge_files/)
4. 일반 새 채팅과 프로젝트 안의 새 채팅에 같은 시연 문장을 넣고, 두 응답이 효과 주장과 미보고 항목을 어떻게 처리하는지 확인합니다. [비교 방법과 확인 기준](chatgpt-edu-pack/02_before_after_test_prompts.md)
5. ChatGPT Edu 답변의 DOI·PMID 실존 확인, `[HOLD]` 해제 및 연구자 원문 대조 기록, PRISMA 산술 검산은 **설치 없는 웹 워크벤치**(`docs/index.html` 또는 GitHub Pages)에서 마무리할 수 있습니다.

내 연구에 적용할 때는 “**[연구 주제]의 주제 프로필을 만들어 줘. 확인하지 못한 출처와 수치를 표시해 줘**”라고 요청해 시작할 수 있습니다.

## 참고 자료

| 확인할 내용 | 문서 |
|---|---|
| 3분 원스톱 세팅 절차 · 내장 검산 스크립트 | [세팅 가이드](chatgpt-edu-pack/00_quick_setup_guide.md) · [validator.py](chatgpt-edu-pack/validator.py) |
| 웹 워크벤치 (DOI·PMID 실존 조회 · `[HOLD]` 대조 보드) | [docs/index.html](docs/index.html) |
| 문헌고찰, 진료지침 비교, 공개데이터 분석 절차 | [K1 연구 절차](chatgpt-edu-pack/knowledge_files/K1_review_and_cpg_protocols.md) |
| 근거 검토 기준과 연구 변경·AI 사용 기록 | [K2 검토와 기록](chatgpt-edu-pack/knowledge_files/K2_audit_council_and_logging.md) |
| 주제 프로필과 보고서 작성 양식 | [K3 문서 양식](chatgpt-edu-pack/knowledge_files/K3_templates_and_dryrun_example.md) |
| 연구·임상 용어와 다른 AI 환경에서 참고할 지침 | [용어집](docs/glossary.md) · [마크다운 지침 모음](universal-skills/) |
| 저장소 인용과 라이선스 | [인용 정보](CITATION.cff) · [MIT 라이선스](LICENSE) |

연구에 사용한 저장소 버전, AI를 사용한 단계, 연구자의 원문 확인 방법을 기록하세요. 이 프로젝트는 연구와 학습을 위한 자료입니다. 개별 환자의 진단과 치료에는 의료 전문가의 판단이 필요합니다.
