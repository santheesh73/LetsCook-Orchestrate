"""Per-case Evidence / Reasoning / Decision sections for evaluation.md, built only from the run's row and trace (no model, no letscook import)."""
from __future__ import annotations

import json


def _opened(trace: dict) -> tuple[int, int]:
    m = {i for e in trace.get("opened_records", []) if e["opened_by"] == "model" for i in e["record_ids"]}
    c = {i for e in trace.get("opened_records", []) if e["opened_by"] == "code" for i in e["record_ids"]} - m
    return len(m), len(c)


def case_section(row: dict, trace: dict | None, verdict: str, reasons: list[str]) -> str:
    cited = [r["source_id"] for r in json.loads(row["evidence_refs_json"])]
    head = f"### {row['case_id']}: {verdict}"
    if not trace:
        return "\n".join([head, "**Evidence** cited " + f"{len(cited)} records; no trace for this case.", "**Reasoning** n/a (no trace).",
                          f"**Decision** {_decision(row)}; verifier: {'; '.join(reasons)[:200]}", ""])
    inv, opt = trace.get("investigation", {}), trace.get("optimality", {})
    mo, co = _opened(trace)
    findings = len(inv.get("findings", []))
    ev = (f"**Evidence** cited {len(cited)} records ({', '.join(cited[:6])}{', ...' if len(cited) > 6 else ''}); "
          f"model-opened {mo}, code-opened {co} of the opened records.")
    rs = (f"**Reasoning** parse {trace.get('parse', {}).get('status', 'n/a')}; investigation {inv.get('steps', 0)} steps, "
          f"{findings} findings kept, {inv.get('dropped', 0)} finding dropped"
          f"{', step cap hit' if inv.get('cap_hit') else ''}; optimality {opt.get('method', 'n/a')}: "
          f"{'ok' if opt.get('ok') else ('not applicable' if not opt.get('checked') else 'VIOLATION ' + str(opt.get('why', '')))}.")
    return "\n".join([head, ev, rs, f"**Decision** {_decision(row)}; verifier: {'; '.join(reasons)[:200]}", ""])


def _decision(row: dict) -> str:
    allocs = json.loads(row["allocations_json"])
    funded = ", ".join(f"{a['ad_variant_id']} in {a['scope']['scope_id']} ${a['allocation_usd']:g}" for a in allocs) or "no spend"
    return f"{funded}; ${float(row['unallocated_budget_usd']):g} unallocated"


def holdout_score(labels: list[dict], rows: dict[str, dict]) -> tuple[int, int]:
    """(matches, total) on holdout rows: allocations and unallocated amount only."""
    ok = n = 0
    for lab in labels:
        if not lab.get("holdout") or lab["case_id"] not in rows:  # a partial run (--limit) has no row for some holdout labels
            continue
        r, exp = rows[lab["case_id"]], lab["expected"]
        got = sorted((a["ad_variant_id"], a["scope"]["scope_id"], a["allocation_usd"]) for a in json.loads(r["allocations_json"]))
        want = sorted((a["ad"], a["scope"], a["usd"]) for a in exp.get("allocations", []))
        n += 1
        ok += got == want and float(r["unallocated_budget_usd"]) == float(exp.get("unallocated_usd", 0))
    return ok, n
