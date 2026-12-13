"""Writer: exact header, compact JSON, LF, schema-validated cells."""
from __future__ import annotations

import csv
from pathlib import Path

from .types import JSON_COLUMNS, OUTPUT_COLUMNS, Row, compact, validate_cell


def row_to_record(row: Row) -> dict:
    rec = {
        "case_id": row.case_id,
        "allocations_json": compact(row.allocations),
        "unallocated_budget_usd": compact(row.unallocated_budget_usd),
        "decision_metrics_json": compact(row.decision_metrics),
        "creative_recommendations_json": compact(row.creative_recommendations),
        "comparisons_json": compact(row.comparisons),
        "evidence_refs_json": compact(row.evidence_refs),
        "rationale": row.rationale,
    }
    for c in JSON_COLUMNS:
        validate_cell(c, rec[c])
    return rec


class RunInvalid(ValueError):
    """The run failed its own validation; nothing is written."""


DECISION = {"decided", "unresolved"}
EXECUTION = {"ok", "failed"}
METRIC_STATUS = {"confirmed", "pending", "unavailable", "partial_window", "projected"}
BUDGET_TOL = 0.01  # chosen: money is whole dollars or 2 dp


def _row_problems(r: Row, budget: float | None) -> list[str]:
    out = []
    if r.decision_status not in DECISION:
        out.append(f"{r.case_id}: decision_status {r.decision_status!r}")
    if r.execution_status not in EXECUTION:
        out.append(f"{r.case_id}: execution_status {r.execution_status!r}")
    if not (r.rationale or "").strip():
        out.append(f"{r.case_id}: empty rationale")
    for m in r.decision_metrics:
        for side in ("primary", "secondary"):
            st = (m.get(side) or {}).get("status")
            if st is not None and st not in METRIC_STATUS:
                out.append(f"{r.case_id}: {side} status {st!r}")
    if budget is not None and r.execution_status == "ok":
        spent = sum(a["allocation_usd"] for a in r.allocations)
        if abs(spent + float(r.unallocated_budget_usd) - budget) > BUDGET_TOL:
            out.append(f"{r.case_id}: budget {budget:g} != allocated {spent:g} + unallocated {float(r.unallocated_budget_usd):g}")
    return out


def validate_run(rows: list[Row], cases: list[dict]) -> list[str]:
    """Problems that must stop the run before output.csv is written (empty list = valid)."""
    out = []
    if len(rows) != len(cases):
        out.append(f"row count {len(rows)} != input {len(cases)}")
    ids = [r.case_id for r in rows]
    if ids != [c["case_id"] for c in cases]:
        out.append("case_id coverage or order differs from the input")
    budgets = {c["case_id"]: float(c["budget_usd"]) for c in cases}
    for r in rows:
        out += _row_problems(r, budgets.get(r.case_id))
    return out


def check_file(path: Path, n_rows: int) -> list[str]:
    """Re-read the written file: exact header, row count, UTF-8, LF only, one-line JSON cells."""
    raw = path.read_bytes()
    out = []
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return ["not valid UTF-8"]
    if b"\r" in raw:
        out.append("file contains CR (LF only required)")
    recs = list(csv.DictReader(text.splitlines(keepends=False)))
    if text.split("\n", 1)[0].split(",") != OUTPUT_COLUMNS:
        out.append("header differs from the required columns")
    if len(recs) != n_rows:
        out.append(f"{len(recs)} data rows, expected {n_rows}")
    return out


def write_csv(rows: list[Row], path: Path, cases: list[dict] | None = None) -> None:
    if cases is not None:
        problems = validate_run(rows, cases)
        if problems:
            raise RunInvalid("; ".join(problems[:10]) + (f" (+{len(problems) - 10} more)" if len(problems) > 10 else ""))
    tmp = Path(str(path) + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(row_to_record(r))
    tmp.replace(path)
    if cases is not None:
        bad = check_file(path, len(rows))
        if bad:
            raise RunInvalid("; ".join(bad))
