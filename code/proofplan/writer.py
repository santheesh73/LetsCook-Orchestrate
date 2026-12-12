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


def write_csv(rows: list[Row], path: Path) -> None:
    tmp = Path(str(path) + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(row_to_record(r))
    tmp.replace(path)
