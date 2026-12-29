# Clinical Evidence Lab

간호·보건 분야에서 문헌고찰을 할 때, **보고서에 쓰려는 문장이 논문이나 진료지침으로 뒷받침되는지** 점검하는 ChatGPT 프로젝트입니다. 확인이 필요한 출처와 해석을 표시하고 수정 문장을 제안합니다. 연구자가 원문을 대조하고 최종 문장을 확정합니다.

## 검토 예시

이명 관리 앱 범위문헌고찰에 연구 10편을 포함했다고 가정한 예시입니다. 증상 기록 기능이 있는 앱을 다룬 7편 중 6편이 이명 불편 점수의 통계적으로 유의한 감소를 보고했습니다. 나머지 3편의 본문에는 알림 기능이 언급되지 않았습니다.

| 처음 쓴 문장 | 검토 후 문장 예시 |
|---|---|
| 증상 기록 기능이 이명을 개선하는 효과가 입증되었다. | 증상 기록 기능이 있는 앱을 다룬 7편 중 6편이 이명 불편 점수의 유의한 감소를 보고했다. 기능 자체의 효과를 판단하려면 그 기능을 따로 평가한 근거가 필요하다. |
| 나머지 3편의 앱에는 알림 기능이 없었다. | 해당 연구 3편의 알림 기능은 ‘미보고’로 기록했다. |

[이명 앱과 당뇨병 앱 시연 프롬프트](chatgpt-edu-pack/02_before_after_test_prompts.md)

## ChatGPT Edu에서 시작하기

1. ChatGPT Edu에서 **새 프로젝트**를 만듭니다.
2. [설정 가이드](chatgpt-edu-pack/01_project_instructions.md)의 복사용 블록을 **프로젝트 지침**에 붙여넣습니다.
3. [업로드할 파일 3개](chatgpt-edu-pack/knowledge_files/)에서 `K1`, `K2`, `K3`를 프로젝트에 추가합니다.
4. 프로젝트 안의 새 채팅에서 [시연 2](chatgpt-edu-pack/02_before_after_test_prompts.md)를 실행합니다. 기능 자체의 효과와 점수 변화를 구분하고 알림 기능을 `미보고`로 남기는지 확인합니다.

내 주제로 시작하려면 “**[연구 주제]의 주제 프로필을 만들어 줘. 확인하지 못한 출처와 수치를 표시해 줘**”라고 입력하세요. 주제 프로필(`domain_profile.md`)에는 연구 대상, 선정 기준, 기준 진료지침, 결과 측정도구를 기록합니다. [제2형 당뇨병 주제 프로필 예시](examples/diabetes-self-management-dryrun/domain_profile.md)

## 검토가 진행되는 방식

**공통 검토 규칙**은 출처와 주장 범위를 확인하는 절차를 정합니다. **주제 프로필**은 그 절차에 사용할 연구 질문과 임상 자료를 제공합니다. 출처가 확인되지 않았거나 결론이 자료보다 강하면 AI에 `[HOLD]`를 표시하고 확인할 자료와 수정 조건을 제시하도록 지시합니다.

![공통 규칙, 주제 프로필, 연구 초안이 검토에 들어가고 연구자가 원문을 확인하는 과정](docs/architecture.png)

다른 AI 도구에서 쓰는 경우, 해당 환경이 지침 파일과 작업별 마크다운을 어떻게 읽는지 확인한 뒤 필요한 파일을 적용하세요. [공통 규칙과 작업별 스킬](universal-skills/)

## 더 읽기

| 필요한 내용 | 문서 |
|---|---|
| 문헌고찰, 진료지침 비교, 공개데이터 분석 절차 | [K1 실행 절차](chatgpt-edu-pack/knowledge_files/K1_review_and_cpg_protocols.md) |
| 여섯 기준의 근거 검토, 네 관점의 검토, AI 사용 기록 | [K2 검토와 기록](chatgpt-edu-pack/knowledge_files/K2_audit_council_and_logging.md) |
| 주제 프로필과 검토·기록 양식 | [K3 출력 양식](chatgpt-edu-pack/knowledge_files/K3_templates_and_dryrun_example.md) |
| 처음 보는 연구·임상 용어 | [용어집](docs/glossary.md) |
| 당뇨병 연구 주제에 양식을 적용한 범위 | [적용 예시 보고서](examples/diabetes-self-management-dryrun/generalization_verification_report.md) |
| 저장소 인용 양식과 라이선스 | [인용 정보](CITATION.cff) · [MIT 라이선스](LICENSE) |

연구에 사용한 저장소 버전, AI를 사용한 단계, 원문 확인 방법을 기록하세요. 프로젝트는 연구·학습을 지원하며 개별 환자의 진단이나 치료에는 의료 전문가의 판단이 필요합니다.
