"""Metamorphic invariants: mutate the evidence, rerun the agent, check what must (not) change.
This tests the agent, so it imports it; the verifier checks (checks.py) stay independent."""
from __future__ import annotations

import csv
import os
import sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

os.environ["LETSCOOK_PARSE"] = "scanner"  # invariants are tested on the deterministic reading; the model parse is paid and cached
os.environ["LETSCOOK_WORDING"] = "0"  # invariants test decisions and evidence use; mutated evidence must not trigger paid model calls
os.environ["LETSCOOK_INVESTIGATE"] = "off"  # invariants test decisions; the investigation loop is paid and advisory
sys.path.insert(0, str(Path(__file__).resolve().parent))
from checks import CODE, ROOT  # noqa: E402

sys.path.insert(0, str(CODE))
from letscook.agent import Agent  # noqa: E402
from letscook.db import DB  # noqa: E402
from letscook.scanner import scan  # noqa: E402


def key(row):
    return (tuple(sorted((a["ad_variant_id"], a["scope"]["scope_id"], a["allocation_usd"]) for a in row.allocations)),
            row.unallocated_budget_usd,
            tuple(sorted((m["ad_variant_id"], m["scope"]["scope_id"], str(m["primary"]), str(m["secondary"]))
                         for m in row.decision_metrics)))


def deliveries(agent, case):
    return agent.db.q("SELECT d.* FROM delivery_report d JOIN case_scopes s ON s.scope_id=d.scope_id WHERE s.case_id=?",
                      case["case_id"])


def fresh():
    return Agent(DB())


def late_report(a, case):
    nxt = (date.fromisoformat(case["as_of"]) + timedelta(days=400)).isoformat()
    for i, d in enumerate(deliveries(a, case)):
        a.db.con.execute("INSERT INTO outcome_reports VALUES (?,?,?,?,?,?,?,?)",
                         (f"mm_late_{i}", d["delivery_id"], case["success_event"], "outcome", 99999, nxt, None,
                          "Signed final reconciliation."))


def dashboard_export(a, case):
    for i, d in enumerate(deliveries(a, case)):
        for back in range(0, 60):  # newest free date on or before as_of (unique per delivery/event/date)
            day = (date.fromisoformat(case["as_of"]) - timedelta(days=back)).isoformat()
            try:
                a.db.con.execute("INSERT INTO outcome_reports VALUES (?,?,?,?,?,?,?,?)",
                                 (f"mm_dash_{i}", d["delivery_id"], case["success_event"], "outcome", 99999,
                                  day, None, "Operational dashboard export. Rolling counts."))
                break
            except Exception:
                continue


def other_campaign_noise(a, case):
    other = a.db.q("SELECT ad_id FROM ads WHERE campaign_id<>? AND ad_source='campaign' ORDER BY ad_id LIMIT 1", case["campaign_id"])[0]
    sc = a.db.q("SELECT scope_id FROM case_scopes WHERE case_id=? ORDER BY scope_id", case["case_id"])[0]["scope_id"]
    a.db.con.execute("INSERT INTO delivery_report VALUES (?,?,?,?,?,?,?,?,?)",
                     ("mm_noise", sc, case["as_of"], 100, 10, 10, None, 1.0, other["ad_id"]))
    a.db.con.execute("INSERT INTO outcome_reports VALUES (?,?,?,?,?,?,?,?)",
                     ("mm_noise_o", "mm_noise", case["success_event"], "outcome", 99999, case["as_of"], None, None))


def unchanged(base, mut, case):
    return key(base) == key(mut)


def run(sample_step=4) -> tuple[Counter, list[str]]:
    cases = list(csv.DictReader(open(ROOT / "dataset" / "marketing_requests.csv", encoding="utf-8", newline="")))[::sample_step]
    base_agent = fresh()
    res, bad = Counter(), []
    for case in cases:
        base = base_agent.solve(case)
        mode = scan(case)["allocation"]["mode"]
        for name, mut in (("late_report", late_report), ("dashboard_export", dashboard_export),
                          ("other_campaign_noise", other_campaign_noise)):
            a = fresh()
            mut(a, case)
            ok = unchanged(base, a.solve(case), case)
            res[(name, ok)] += 1
            if not ok:
                bad.append(f"{case['case_id']}: {name} changed the row")
        if base.allocations and mode in ("greedy", "volume", "net_value"):
            sid = base.allocations[0]["scope"]["scope_id"]
            a = fresh()  # funded scope made ineligible -> never funded afterwards
            a.db.con.execute("UPDATE case_scopes SET eligible=0 WHERE scope_id=?", (sid,))
            ok = all(x["scope"]["scope_id"] != sid for x in a.solve(case).allocations)
            res[("scope_made_ineligible", ok)] += 1
            if not ok:
                bad.append(f"{case['case_id']}: ineligible scope still funded")
            a = fresh()  # binding cap tightened -> scope allocation respects new cap
            a.db.con.execute("UPDATE case_scopes SET max_spend_usd=max_spend_usd/2 WHERE scope_id=? AND max_spend_usd IS NOT NULL", (sid,))
            row = a.solve(case)
            cap = a.db.q("SELECT max_spend_usd c FROM case_scopes WHERE scope_id=?", sid)[0]["c"]
            ok = cap is None or sum(x["allocation_usd"] for x in row.allocations if x["scope"]["scope_id"] == sid) <= cap + 1e-6
            res[("binding_cap_tightened", ok)] += 1
            if not ok:
                bad.append(f"{case['case_id']}: tightened cap exceeded")
        if mode in ("greedy", "volume") and base.allocations:
            hi = dict(case, budget_usd=str(float(case["budget_usd"]) * 1.5))
            more = base_agent.solve(hi)
            ok = sum(x["allocation_usd"] for x in more.allocations) >= sum(x["allocation_usd"] for x in base.allocations) - 1e-6
            res[("budget_raised", ok)] += 1
            if not ok:
                bad.append(f"{case['case_id']}: budget raise reduced spend")
    return res, bad


def shuffle_check() -> tuple[int, int]:
    """Reverse the physical row order of every table in a dataset copy; output.csv must be byte-identical."""
    import os
    import shutil
    import sqlite3
    import tempfile

    from letscook.writer import write_csv
    with tempfile.TemporaryDirectory() as tmp:
        dst = Path(tmp) / "dataset"
        dst.mkdir()
        for f in ROOT.joinpath("dataset").glob("*.sqlite"):
            shutil.copy(f, dst / f.name)
            con = sqlite3.connect(dst / f.name)
            for (t, sql) in con.execute("SELECT name, sql FROM sqlite_master WHERE type='table'").fetchall():
                con.execute(f'ALTER TABLE "{t}" RENAME TO "{t}_o"')
                con.execute(sql)
                con.execute(f'INSERT INTO "{t}" SELECT * FROM "{t}_o" ORDER BY rowid DESC')
                con.execute(f'DROP TABLE "{t}_o"')
            con.commit()
            con.close()
        with open(ROOT / "dataset" / "marketing_requests.csv", encoding="utf-8", newline="") as fh:
            cases = list(csv.DictReader(fh))
        outs = []
        for name, db in (("base", DB()), ("shuffled", DB(dst))):
            ag = Agent(db)
            p = Path(tmp) / f"{name}.csv"
            write_csv([ag.solve(c) for c in cases], p)
            outs.append(p.read_bytes())
        os.sync()
    return (1, 0) if outs[0] == outs[1] else (0, 1)


def main() -> int:
    res, bad = run()
    held, violated = shuffle_check()
    res[("shuffle_all_tables_reversed", True)] += held
    res[("shuffle_all_tables_reversed", False)] += violated
    if violated:
        bad.append("shuffle: output.csv differs after reversing every table's row order")
    names = sorted({n for n, _ in res})
    lines = ["# Metamorphic invariants", "", "| mutation | held | violated |", "|---|---|---|"]
    lines += [f"| {n} | {res[(n, True)]} | {res[(n, False)]} |" for n in names]
    lines += ["", *(f"- {b}" for b in bad[:40])]
    (Path(__file__).resolve().parent / "metamorphic.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print({n: (res[(n, True)], res[(n, False)]) for n in names}, f"violations={len(bad)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
