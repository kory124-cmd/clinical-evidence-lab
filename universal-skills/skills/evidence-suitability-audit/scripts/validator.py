#!/usr/bin/env python3
"""
Clinical Evidence Lab — Deterministic Evidence & Reproducibility Validator
Pure Python 3 standard library (zero external dependencies).

Subcommands:
  prisma     Validate PRISMA 2020 / PRISMA-ScR flow counts (arithmetic & unit checks)
  coding     Check extraction CSV/JSON for 3-value coding violations ('미보고' vs 0 / blank)
  citations  Extract and format-check DOI & PMID tokens and unverified placeholders
  ai-log     Verify completeness of the 6-item AI use disclosure record
  selftest   Run built-in valid & invalid test cases

Usage examples:
  python3 validator.py prisma --json '{"identified": 120, "duplicates": 30, "screened": 90, "excluded_title_abstract": 65, "sought": 25, "not_retrieved": 2, "assessed": 23, "excluded_fulltext": 13, "included_reports": 10, "included_studies": 8}'
  python3 validator.py coding extraction.csv
  python3 validator.py citations draft.md
  python3 validator.py ai-log ai_log.json
  python3 validator.py selftest
"""

import argparse
import csv
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

DOI_RE = re.compile(r"\b(10\.\d{4,9}/[^\s\"'<>\]\),;]+)", re.IGNORECASE)
PMID_RE = re.compile(r"\bPMID\s*[:#]?\s*(\d{5,9})\b", re.IGNORECASE)

REQUIRED_AI_LOG_FIELDS = [
    ("model_and_version", "모델명과 버전 (예: ChatGPT Edu / GPT-6.2 Sol Medium)"),
    ("task_stage", "사용 단계 (예: 서론 감사, 자료추출 보조, 검색어 초안)"),
    ("prompt_location", "프롬프트·규칙 보관 위치 (예: 프로젝트 지침 + K1~K3)"),
    ("run_date_and_count", "실행일 및 횟수 (예: 2026-12-30, 1회)"),
    ("human_verification", "인간 연구자 원문 대조 방식 및 검증자"),
    ("discrepancies_and_resolution", "불일치 건수 및 해결 내용 (검증 전이면 미산정 명시)"),
]

ZERO_LIKE = {"0", "0.0", "none", "n/a", "na", "-", "—", "없음", "x", "false"}
UNREPORTED_LIKE = {"미보고", "not reported", "nr", "언급 없음"}
EXPLICIT_ABSENT_LIKE = {"명시적으로 없음", "explicitly absent", "없다고 명시"}


def _clean_doi(raw: str) -> str:
    return raw.rstrip(".,;:)")


def validate_prisma(data: Dict[str, Any]) -> Dict[str, Any]:
    errors: List[str] = []
    warnings: List[str] = []
    checks: List[Dict[str, Any]] = []

    def get_int(key: str, default: int = 0) -> int:
        val = data.get(key, default)
        if val is None or val == "":
            return default
        if not isinstance(val, int) or isinstance(val, bool) or val < 0:
            errors.append(f"'{key}' 값이 0 이상의 정수가 아닙니다: {val!r}")
            return 0
        return val

    identified = get_int("identified")
    duplicates = get_int("duplicates")
    removed_auto = get_int("removed_before_screening_other", 0)
    screened = get_int("screened")
    excl_ta = get_int("excluded_title_abstract")
    sought = get_int("sought")
    not_retrieved = get_int("not_retrieved")
    assessed = get_int("assessed")
    excl_ft = get_int("excluded_fulltext")
    included_reports = get_int("included_reports")
    included_studies = get_int("included_studies", included_reports)

    def check_eq(name: str, lhs: int, rhs: int, expr: str) -> None:
        ok = lhs == rhs
        checks.append({"check": name, "expression": expr, "expected": lhs, "actual": rhs, "pass": ok})
        if not ok:
            errors.append(f"[산술 불일치] {name}: {expr} → 계산값 {lhs}, 입력값 {rhs}")

    check_eq(
        "식별 → 스크리닝",
        identified - duplicates - removed_auto,
        screened,
        f"{identified} - {duplicates} - {removed_auto} == {screened}",
    )
    check_eq(
        "스크리닝 → 원문 확보 요청",
        screened - excl_ta,
        sought,
        f"{screened} - {excl_ta} == {sought}",
    )
    check_eq(
        "원문 확보 요청 → 원문 적격성 평가",
        sought - not_retrieved,
        assessed,
        f"{sought} - {not_retrieved} == {assessed}",
    )
    check_eq(
        "원문 적격성 평가 → 최종 포함 보고서",
        assessed - excl_ft,
        included_reports,
        f"{assessed} - {excl_ft} == {included_reports}",
    )

    if included_studies > included_reports:
        errors.append(
            f"[단위 오류] 포함 연구 수({included_studies})가 포함 보고서 수({included_reports})보다 클 수 없습니다."
        )
    elif "included_studies" not in data:
        warnings.append(
            "포함 연구 수('included_studies')가 입력되지 않았습니다. 동일 시험의 동반보고서 중복 집계를 막기 위해 보고서 수와 연구 수를 분리 기록하세요."
        )

    return {
        "module": "prisma",
        "pass": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "checks": checks,
    }


def validate_coding_rows(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    errors: List[str] = []
    warnings: List[str] = []
    stats = {
        "total_rows": len(rows),
        "reported": 0,
        "explicitly_absent": 0,
        "unreported": 0,
        "blank_or_zero_ambiguous": 0,
    }

    for i, row in enumerate(rows, 1):
        row_id = row.get("study_id") or row.get("id") or f"Row {i}"
        feature = row.get("feature") or row.get("item") or ""
        raw_status = str(row.get("status", "")).strip()
        norm = raw_status.lower()
        source_loc = str(row.get("source_location", "")).strip()

        if norm == "" or norm in ZERO_LIKE:
            stats["blank_or_zero_ambiguous"] += 1
            errors.append(
                f"[{row_id}] {feature}: 상태값 '{raw_status or '(빈칸)'}' 발견 — '미보고'와 '명시적으로 없음'을 0/빈칸/없음으로 섞지 마세요."
            )
        elif norm in UNREPORTED_LIKE:
            stats["unreported"] += 1
        elif norm in EXPLICIT_ABSENT_LIKE:
            stats["explicitly_absent"] += 1
            if not source_loc:
                warnings.append(
                    f"[{row_id}] {feature}: '명시적으로 없음'은 원문에서 부재를 확인한 근거 위치(쪽수·표 등)를 함께 기록해야 합니다."
                )
        elif norm in {"보고됨", "reported", "있다고 보고함", "yes"}:
            stats["reported"] += 1
            if not source_loc:
                warnings.append(
                    f"[{row_id}] {feature}: '보고됨' 항목에 원문 위치('source_location')가 비어 있습니다."
                )
        else:
            warnings.append(
                f"[{row_id}] {feature}: 비표준 상태값 '{raw_status}' — '보고됨' / '명시적으로 없음' / '미보고' 3값 사용을 권장합니다."
            )

    return {
        "module": "coding",
        "pass": len(errors) == 0,
        "stats": stats,
        "errors": errors,
        "warnings": warnings,
    }


def validate_citations_text(text: str) -> Dict[str, Any]:
    dois = sorted({_clean_doi(m) for m in DOI_RE.findall(text)})
    pmids = sorted(set(PMID_RE.findall(text)))
    unverified_flags = len(re.findall(r"\[미확인\s*[—-]\s*원문\s*대조\s*필요\]", text))
    hold_flags = len(re.findall(r"\[HOLD[^\]]*\]", text))

    warnings: List[str] = []
    if not dois and not pmids:
        warnings.append("텍스트에서 DOI 또는 PMID가 발견되지 않았습니다. 원문 식별자를 확인하거나 '[미확인 — 원문 대조 필요]'를 표시하세요.")

    overclaim_hits = []
    for kw in ["효과가 입증되었", "효과적임이 입증", "완벽히 차단", "원천 차단", "전국 이명 환자의 72.3%"]:
        if kw in text:
            overclaim_hits.append(kw)
    if overclaim_hits:
        warnings.append(
            f"과잉 주장 의심 표현 발견: {', '.join(overclaim_hits)} — 근거 확실성·표본 범위에 맞춰 표현을 점검하세요."
        )

    return {
        "module": "citations",
        "pass": True,
        "dois": dois,
        "pmids": pmids,
        "counts": {
            "unique_dois": len(dois),
            "unique_pmids": len(pmids),
            "unverified_flags": unverified_flags,
            "hold_flags": hold_flags,
        },
        "note": "형식 추출만 수행했습니다. 실존 여부는 웹 워크벤치(PubMed·CrossRef API) 또는 원문 PDF에서 반드시 확인하세요.",
        "warnings": warnings,
    }


def validate_ai_log(data: Dict[str, Any]) -> Dict[str, Any]:
    missing: List[str] = []
    present: List[str] = []
    for key, label in REQUIRED_AI_LOG_FIELDS:
        val = str(data.get(key, "")).strip()
        if not val:
            missing.append(f"{key} ({label})")
        else:
            present.append(key)

    return {
        "module": "ai-log",
        "pass": len(missing) == 0,
        "present_count": len(present),
        "required_count": len(REQUIRED_AI_LOG_FIELDS),
        "missing": missing,
    }


def run_selftest() -> int:
    print("=== Clinical Evidence Lab validator.py selftest ===")

    good_prisma = validate_prisma({
        "identified": 120,
        "duplicates": 30,
        "screened": 90,
        "excluded_title_abstract": 65,
        "sought": 25,
        "not_retrieved": 2,
        "assessed": 23,
        "excluded_fulltext": 13,
        "included_reports": 10,
        "included_studies": 8,
    })
    assert good_prisma["pass"] is True, good_prisma

    bad_prisma = validate_prisma({
        "identified": 120,
        "duplicates": 30,
        "screened": 95,
        "excluded_title_abstract": 65,
        "sought": 25,
        "not_retrieved": 2,
        "assessed": 23,
        "excluded_fulltext": 13,
        "included_reports": 10,
        "included_studies": 12,
    })
    assert bad_prisma["pass"] is False and len(bad_prisma["errors"]) >= 2, bad_prisma

    coding_res = validate_coding_rows([
        {"study_id": "S1", "feature": "증상 기록", "status": "보고됨", "source_location": "p.4"},
        {"study_id": "S2", "feature": "알림", "status": "0", "source_location": ""},
        {"study_id": "S3", "feature": "알림", "status": "미보고", "source_location": ""},
        {"study_id": "S4", "feature": "알림", "status": "명시적으로 없음", "source_location": "Table 2"},
    ])
    assert coding_res["pass"] is False and coding_res["stats"]["blank_or_zero_ambiguous"] == 1

    cit_res = validate_citations_text(
        "Park et al. (2026) DOI 10.21053/ceo.2026-00130, PMID 41544374 [미확인 — 원문 대조 필요] [HOLD]"
    )
    assert cit_res["counts"]["unique_dois"] == 1 and cit_res["counts"]["unique_pmids"] == 1

    log_bad = validate_ai_log({"model_and_version": "GPT-6.2 Sol Medium"})
    assert log_bad["pass"] is False and len(log_bad["missing"]) == 5

    log_good = validate_ai_log({k: "ok" for k, _ in REQUIRED_AI_LOG_FIELDS})
    assert log_good["pass"] is True

    print("ALL SELFTESTS PASSED (prisma valid/invalid, coding 3-value, citations, ai-log).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Clinical Evidence Lab deterministic validator")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_prisma = sub.add_parser("prisma", help="Validate PRISMA flow counts")
    p_prisma.add_argument("file", nargs="?", help="Path to JSON file with PRISMA counts")
    p_prisma.add_argument("--json", dest="json_str", help="Inline JSON string with PRISMA counts")

    p_coding = sub.add_parser("coding", help="Validate 3-value coding in CSV/JSON file")
    p_coding.add_argument("file", help="Path to CSV or JSON extraction file")

    p_cit = sub.add_parser("citations", help="Extract & check DOI/PMID and flags in text/md file")
    p_cit.add_argument("file", help="Path to text or markdown file")

    p_log = sub.add_parser("ai-log", help="Validate 6-item AI use disclosure JSON file")
    p_log.add_argument("file", help="Path to JSON file")

    sub.add_parser("selftest", help="Run built-in unit checks")

    args = parser.parse_args()

    if args.cmd == "selftest":
        return run_selftest()

    if args.cmd == "prisma":
        if args.json_str:
            data = json.loads(args.json_str)
        elif args.file:
            data = json.loads(Path(args.file).read_text(encoding="utf-8"))
        else:
            parser.error("Provide either a JSON file path or --json '{...}'")
        res = validate_prisma(data)
    elif args.cmd == "coding":
        path = Path(args.file)
        if path.suffix.lower() == ".json":
            rows = json.loads(path.read_text(encoding="utf-8"))
        else:
            with path.open("r", encoding="utf-8-sig", newline="") as f:
                rows = list(csv.DictReader(f))
        res = validate_coding_rows(rows)
    elif args.cmd == "citations":
        text = Path(args.file).read_text(encoding="utf-8")
        res = validate_citations_text(text)
    elif args.cmd == "ai-log":
        data = json.loads(Path(args.file).read_text(encoding="utf-8"))
        res = validate_ai_log(data)
    else:
        return 1

    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0 if res.get("pass", True) else 1


if __name__ == "__main__":
    sys.exit(main())
