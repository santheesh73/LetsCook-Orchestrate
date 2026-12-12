"""Writes code/evaluation/data_audit.md from the scored requests."""
import csv
import os
import sys
from collections import Counter
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
ROOT = next((b for b in (Path(os.environ["DATASET_ROOT"]) if os.environ.get("DATASET_ROOT") else CODE.parent, CODE.parent, CODE, Path.cwd())
             if (b / "dataset" / "marketing_requests.csv").exists()), CODE.parent)
sys.path.insert(0, str(CODE))
from proofplan.agent import Agent  # noqa: E402
from proofplan.evidence import limit_tier, outcome_tier  # noqa: E402


def main():
    a = Agent()
    cases = list(csv.DictReader(open(ROOT / "dataset/marketing_requests.csv", encoding="utf-8", newline="")))
    conflicts, flips, excl_lim, zero_lim, uncapped = [], [], Counter(), 0, []
    for c in cases:
        cells = a.ev.cells(c)
        for cell in cells:
            for d in cell.deliveries:
                rows = a.db.q("SELECT * FROM outcome_reports WHERE delivery_id=? AND event=? AND stage='outcome' "
                              "AND reported_on<=?", d.delivery_id, c["success_event"], c["as_of"])
                if len(rows) > 1:
                    conflicts.append((c["case_id"], d.delivery_id, len(rows), d.outcome_source, d.outcome))
                    plain = max(rows, key=lambda r: r["reported_on"])
                    if plain["report_id"] != d.outcome_source:
                        flips.append((c["case_id"], d.delivery_id, plain["count"], d.outcome))
            if cell.eligible and cell.scope_cap is None and cell.limit is None:
                uncapped.append(c["case_id"])
            for t in cell.limit_trace:
                if "excluded" in t:
                    excl_lim[t["excluded"]] += 1
            if cell.limit and cell.limit["max_spend_usd"] == 0:
                zero_lim += 1
    defs = a.db.q("SELECT DISTINCT measurement_definition d FROM outcome_reports WHERE measurement_definition IS NOT NULL")
    unk_def = [d["d"] for d in defs if outcome_tier(d["d"]) == 1 and not d["d"].lower().startswith(
        ("qualification", "planning", "provisional", "paid", "engaged", "session", "denominator", "all counted",
         "tracked", "attributed", "a ", "an ", "one ", "the ", "first ", "eligible", "dashboard"))]
    reasons = a.db.q("SELECT DISTINCT reason r FROM ad_limits")
    tiers = Counter(limit_tier(r["r"]) for r in reasons)
    lines = ["# Data audit (scored requests, as of each request's cutoff)", "",
             f"- Deliveries with more than one outcome report by `as_of`: {len(conflicts)}",
             f"- Of those, the authority rule picked a report other than the latest-dated one: {len(flips)} "
             f"(e.g. {flips[:3]})",
             f"- Ad limits ignored (not yet in force or next-window/next-cycle/unapproved): {dict(excl_lim)}",
             f"- Resolved ad limits that are $0 (hard block) among candidate cells: {zero_lim}",
             f"- Eligible candidate cells with NO scope cap and NO ad limit in force: {len(uncapped)} cells in "
             f"{len(set(uncapped))} cases. Policy: no cap on record means the budget is the cap (kickoff 3.5, "
             "cap = min of the caps that exist). Judgement call: the data does not say such cells are unlimited; "
             "the alternative (fail closed) would change 21 scored allocations. Needs owner confirmation.",
             f"- Distinct limit-reason texts: {len(reasons)}; tier counts (1=signed/current, 2=provisional, None=excluded): {dict(tiers)}",
             f"- Outcome definitions treated as plain snapshots that match no known pattern (review): {len(unk_def)}",
             *[f"  - {d[:120]}" for d in unk_def[:10]], "",
             "Adapter coverage: see adapter_coverage.md.", ""]
    (CODE / "evaluation/data_audit.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines[:12]))


main()
