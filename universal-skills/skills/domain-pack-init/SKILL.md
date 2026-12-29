---
name: domain-pack-init
description: >-
  Initializes a project-specific clinical domain pack (domain_profile.md, reusable
  audit/brief/preregistration templates, and an append-only decision log) inside a
  workspace so the generalized Clinical Evidence Lab core can run on any nursing or
  clinical topic without domain leakage. Use when starting a new clinical research
  topic or setting up a new workspace.
---

# Domain Pack Initializer (주제별 도메인 팩 초기화)

새 간호·임상 연구에 사용할 주제 프로필과 기록 양식을 만든다. 입력은 연구 질문과 사용자가 제공한 자료다. 출력에서는 사용자가 확정한 기준, 출처를 확인할 후보, 미실행 항목의 상태를 표시한다.

## 초기화 절차

1. **기존 워크스페이스 자산 확인**: 기존 연구 노트·코드·데이터 폴더가 있으면 절대 덮어쓰지 않고 별도 `lab/` 경로를 사용한다.
2. **필수 도메인 슬롯 수집(사용자와 합의)**:
   - 질환/임상 문제 및 감별 경계(원발성 vs 이차성/아형, Red Flags)
   - 연구 유형(`범위문헌고찰` / `체계적 문헌고찰` / `CPG–중재 격차 분석` / `공개데이터 2차 분석`)
   - 핵심 질문 구조(`PCC` 또는 `PICOTS`) 및 선정·제외 기준
   - 기준 임상진료지침(1차 출처 DOI/기관/대상 연령)
   - 핵심 결과 측정도구 및 **MCID** 기준(출처 DOI 포함; 미확정 시 `[미확인 — 원문 대조 필요]` 표기)
   - 적용 간호·행동 이론틀(예: 만성질환 자가돌봄 이론, 건강신념모형 등 — 주제에 맞게 선택)
   - 대상 데이터베이스 목록 및 플랫폼별 시소러스
3. **도메인 팩 파일 생성** (`resources/` 템플릿 복사 및 슬롯 채움):
   - `lab/domain_profile.md` ← [domain_profile_template.md](./resources/domain_profile_template.md)
   - `lab/03_templates/evidence_audit_card.md` ← [evidence_audit_card.md](./resources/evidence_audit_card.md)
   - `lab/03_templates/clinical_concept_brief.md` ← [clinical_concept_brief.md](./resources/clinical_concept_brief.md)
   - `lab/03_templates/experiment_preregistration.md` ← [experiment_preregistration.md](./resources/experiment_preregistration.md)
   - `lab/03_templates/research_decision_log.md` ← [research_decision_log.md](./resources/research_decision_log.md)
   - `lab/04_logs/decision_log.md` (append-only 실사용 로그 초기화)
4. **초기화 검증 체크리스트**:
   - [ ] 개인식별정보(PII) 0건 확인
   - [ ] 확인되지 않은 DOI·MCID 수치는 임의로 채우지 않고 `[미확인 — 원문 대조 필요]`로 남겼는가?
   - [ ] 전역 코어 규칙을 수정하지 않고 주제 고유 사실을 `lab/domain_profile.md`에만 격리했는가?
