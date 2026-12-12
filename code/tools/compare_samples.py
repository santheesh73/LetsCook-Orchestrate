"""Field-level diff of a generated sample CSV vs dataset/sample_output.csv."""
import csv
import json
import os
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
ROOT = next((b for b in (Path(os.environ["DATASET_ROOT"]) if os.environ.get("DATASET_ROOT") else CODE.parent, CODE.parent, CODE, Path.cwd())
             if (b / "dataset" / "marketing_requests.csv").exists()), CODE.parent)


def load(p):
    with open(p, encoding="utf-8", newline="") as f:
        return {r["case_id"]: r for r in csv.DictReader(f)}


def main(gen):
    exp, got = load(ROOT / "dataset/sample_output.csv"), load(gen)
    a_ok = u_ok = m_ok = m_tot = 0
    for cid, e in exp.items():
        g = got[cid]
        ea = {(x["ad_variant_id"], x["scope"]["scope_id"]): x["allocation_usd"] for x in json.loads(e["allocations_json"])}
        ga = {(x["ad_variant_id"], x["scope"]["scope_id"]): x["allocation_usd"] for x in json.loads(g["allocations_json"])}
        a_ok += ea == ga
        u_ok += float(e["unallocated_budget_usd"]) == float(g["unallocated_budget_usd"])
        if ea != ga:
            print("ALLOC", cid, ea, ga)
        key = lambda x: (x["ad_variant_id"], x["scope"]["scope_id"])
        em = {key(x): x for x in json.loads(e["decision_metrics_json"])}
        gm = {key(x): x for x in json.loads(g["decision_metrics_json"])}
        for k, x in em.items():
            m_tot += 1
            y = gm.get(k)
            same = y and all(x["primary"].get(f) == y["primary"].get(f) for f in ("name", "value", "unit", "status")) and \
                all(x["secondary"].get(f) == y["secondary"].get(f) for f in
                    ("name", "value", "unit", "status", "operator", "limit", "meets_limit")) and \
                all(f not in x or x[f] == y.get(f) for f in ("spend_usd", "qualifying_outcomes"))  # worked plan omits them on 4 hand-written entries
            m_ok += bool(same)
            if not same:
                print("METRIC", cid, k, x["primary"], x["secondary"], "|", y and y["primary"], y and y["secondary"])
        if set(gm) - set(em):
            print("EXTRA", cid, set(gm) - set(em))
    print(f"allocations {a_ok}/{len(exp)} unallocated {u_ok}/{len(exp)} metrics {m_ok}/{m_tot}")


main(sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "output_sample.csv"))
