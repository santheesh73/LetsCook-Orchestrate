"""Writes wrong_rows.md: every worked-plan column that misses, and every labelled row whose allocation or unallocated amount
differs from the hand-derived label, each with ONE suspected cause (a hypothesis to test in R4, not a proven fact).
Reads output files only; imports nothing from letscook/. Usage: python3 -I code/evaluation/wrong_rows.py"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sample_accuracy as sa  # noqa: E402

ROOT = sa.ROOT
CAUSE = {  # suspected first failing stage per sample column (hypotheses, checked in R4)
    "creative element (exact label)": "write: our element label vocabulary differs from the worked plan's wording",
    "creative reference (exact)": "investigate/creative: we cite a different copy line or timestamp than the worked plan",
    "creative count": "write: we add or omit a creative entry the worked plan does not",
    "one varied element": "decide/comparisons: the varied-element sentence is split differently from the worked plan",
    "worked-plan citation also cited by us (recall)": "write: evidence_refs omit some records the worked plan cites",
}


def sample_misses() -> list[str]:
    _, per_case = sa.part1(sa.rows(ROOT / "dataset" / "sample_output.csv"), sa.rows(ROOT / "output_sample.csv"))
    out = []
    for cid, res in per_case.items():
        for col, (a, b) in res.items():
            if a < b:
                out.append(f"| {cid} | {col} | {a}/{b} | {CAUSE.get(col, 'unclassified: inspect the trace')} |")
    return out


def label_misses() -> list[str]:
    ours = sa.rows(ROOT / "output.csv")
    out = []
    for lab in json.loads((Path(__file__).parent / "labels.json").read_text(encoding="utf-8")):
        r, exp = ours[lab["case_id"]], lab["expected"]
        got = sorted((a["ad_variant_id"], a["scope"]["scope_id"], a["allocation_usd"]) for a in json.loads(r["allocations_json"]))
        want = sorted((a["ad"], a["scope"], a["usd"]) for a in exp.get("allocations", []))
        if got != want or float(r["unallocated_budget_usd"]) != float(exp.get("unallocated_usd", 0)):
            gap = lab.get("known_gap_in_bank_v0")
            out.append(f"| {lab['case_id']} | allocation/unallocated | {got} vs {want} | {gap or 'unexplained: inspect the trace'} |")
    return out


def known_gaps() -> list[str]:
    labs = json.loads((Path(__file__).parent / "labels.json").read_text(encoding="utf-8"))
    return [f"| {x['case_id']} | {x['known_gap_in_bank_v0']} |" for x in labs if x.get("known_gap_in_bank_v0")]


def main() -> int:
    s, lab = sample_misses(), label_misses()
    text = ["# Wrong rows (R3)", "", "Each cause is a hypothesis for R4, not a proven fact. Holdout labels are never tuned on.", "",
            f"## Worked plans: {len(s)} column misses", "", "| case | column | ours | suspected cause |", "|---|---|---|---|", *s, "",
            f"## Labelled scored rows: {len(lab)} allocation misses of 20", "", "| case | what | ours vs label | suspected cause |", "|---|---|---|---|",
            *(lab or ["| none | | | |"]), "", "## Known gaps recorded with the labels (not allocation misses)", "", "| case | gap |", "|---|---|", *known_gaps(), ""]
    (Path(__file__).parent / "wrong_rows.md").write_text("\n".join(text), encoding="utf-8")
    print(f"sample column misses={len(s)} label allocation misses={len(lab)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
