"""S2 (REQ-A5, A6, A7, X1): the tool layer is the only door to data; the cutoff lives inside the loaders; every read is ledgered."""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from letscook.agent import Agent  # noqa: E402
from letscook.db import DATASET, DB  # noqa: E402
from letscook.tools import Tools, opened_by  # noqa: E402

PKG = Path(__file__).resolve().parents[1] / "letscook"


@pytest.fixture(scope="module")
def sample_case() -> dict:
    return next(csv.DictReader(open(DATASET / "sample_marketing_requests.csv", encoding="utf-8")))


@pytest.fixture(scope="module")
def db() -> DB:
    return DB()


def test_ledger_entries(db, sample_case):
    t = Tools(db)
    t.begin(sample_case)
    sc = t.scopes(sample_case["case_id"])
    e = t.ledger[-1]
    assert e == {"case_id": sample_case["case_id"], "tool": "scopes", "args": {"case_id": sample_case["case_id"]},
                 "record_ids": sorted(s["scope_id"] for s in sc), "opened_by": "code"}
    with opened_by("model"):
        t.ad("ad_01")
    assert t.ledger[-1]["opened_by"] == "model" and t.ledger[-1]["record_ids"] == ["ad_01"]
    t.begin(sample_case)  # a new case run starts an empty ledger
    assert t.ledger == []


def test_cutoff_inside_loaders(db):
    t = Tools(db)
    seen_later = 0
    for case in list(csv.DictReader(open(DATASET / "marketing_requests.csv", encoding="utf-8")))[:80]:
        t.begin(case)
        for sc in t.scopes(case["case_id"]):
            for d in db.q("SELECT delivery_id FROM delivery_report WHERE scope_id=?", sc["scope_id"]):
                raw = db.q("SELECT reported_on FROM outcome_reports WHERE delivery_id=?", d["delivery_id"])
                seen_later += sum(r["reported_on"] > case["as_of"] for r in raw)
                got = t.outcome_reports(d["delivery_id"], case["success_event"], "2099-12-31")  # caller asks for later: clamped
                assert all(r["reported_on"] <= case["as_of"] for r in got)
    assert seen_later > 0  # the data really has later reports to hide


def test_all_reads_go_through_tools():
    offenders = []
    for p in sorted(PKG.glob("*.py")):
        if p.name in {"tools.py", "db.py"}:
            continue
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"\.q\(|\.con\b|sqlite3", line) and not line.lstrip().startswith("#"):
                offenders.append(f"{p.name}:{n}")
    assert offenders == []


def _invent(db: DB) -> dict:
    c = db.con
    c.executemany("INSERT INTO ads VALUES (?,?,?,?,?,?,?)", [
        ("adx_1", "camp_x", "Buy now", "Shop", "", "campaign", "BrandX"),
        ("adx_2", "camp_x", "Peer copy", "Go", "", "peer", "BrandY"),
        ("adx_3", "camp_x", "Second copy", "Shop", "", "campaign", "BrandX")])
    c.execute("INSERT INTO case_scopes VALUES ('scopex_1','case_x','US','Austin','adults','ios','feed','phone','ios','en','25-34',1,100)")
    c.executemany("INSERT INTO delivery_report VALUES (?,?,?,?,?,?,?,?,?)", [
        ("dx_1", "scopex_1", "2026-01-02", 1000, 50, 10, 0, 40.0, "adx_1"),
        ("dx_2", "scopex_1", "2026-01-03", 1000, 50, 10, 0, 40.0, "adx_3"),
        ("dx_3", "scopex_1", "2026-01-03", 1000, 50, 10, 0, 10.0, "adx_2"),   # a peer ad: never fundable
        ("dx_4", "scopex_1", "2026-02-01", 1000, 50, 10, 0, 5.0, "adx_1")])    # delivered after the cutoff
    c.executemany("INSERT INTO outcome_reports VALUES (?,?,?,?,?,?,?,?)", [
        ("ox_1", "dx_1", "evt_x", "outcome", 10, "2026-01-05", None, "Signed review of fulfilled events"),
        ("ox_2", "dx_1", "evt_x", "outcome", 9999, "2026-03-01", None, "Signed review of fulfilled events"),  # future
        ("ox_3", "dx_2", "evt_x", "outcome", None, "2026-01-06", "2026-01-20", "Plain snapshot"),                     # pending
        ("ox_4", "dx_3", "evt_x", "outcome", 50, "2026-01-06", None, "Plain snapshot")])
    c.executemany("INSERT INTO secondary_reports VALUES (?,?,?,?,?,?,?,?)", [
        ("sx_1", "dx_1", "metric_x", 1, 20, 7, "2026-01-05", None),
        ("sx_2", "dx_2", "metric_x", 1, 20, 7, "2026-01-06", None)])
    return {"case_id": "case_x", "campaign_id": "camp_x", "question": "Which ad should we fund with the budget?",
            "as_of": "2026-01-10", "decision_deadline": "2026-01-12", "budget_usd": "100.0", "objective": "cost_per_outcome",
            "success_event": "evt_x", "outcome_value_usd": "", "incentive_cost_usd": "", "secondary_metric": "metric_x",
            "secondary_operator": "<=", "secondary_limit_pct": "10.0"}


def test_madeup_case_future_report_and_null_count():
    """REQ-X1: invented campaign (no sample rows). Future report, NULL count and a peer ad must not change the answer."""
    db = DB()
    case = _invent(db)
    a = Agent(db)
    row = a.solve(case)
    assert [(x["ad_variant_id"], x["allocation_usd"]) for x in row.allocations] == [("adx_1", 100)]
    by_ad = {m["ad_variant_id"]: m for m in row.decision_metrics}
    assert set(by_ad) == {"adx_1", "adx_3"}                       # the peer ad never appears
    assert by_ad["adx_1"]["spend_usd"] == 40 and by_ad["adx_1"]["qualifying_outcomes"] == 10   # not the future 9999, not dx_4's spend
    assert by_ad["adx_3"]["primary"]["status"] == "pending" and by_ad["adx_3"]["primary"]["value"] is None  # NULL is pending, never 0
    opened = a.tools.opened_ids()
    assert not ({"ox_2", "dx_4", "adx_2", "dx_3"} & opened)       # hidden records were never opened
    # injecting more future and dashboard noise changes nothing
    db.con.execute("INSERT INTO outcome_reports VALUES ('ox_9','dx_1','evt_x','outcome',99999,'2026-12-01',NULL,'Signed review of fulfilled events')")
    db.con.execute("INSERT INTO outcome_reports VALUES ('ox_8','dx_1','evt_x','outcome',777,'2026-01-09',NULL,'Operational dashboard export of rolling counts')")
    row2 = Agent(db).solve(case)
    assert (row2.allocations, row2.decision_metrics, row2.unallocated_budget_usd) == (row.allocations, row.decision_metrics, row.unallocated_budget_usd)


def test_peer_ad_never_funded(db):  # REQ-D4: only ad_source='campaign' ads of the request's campaign are funded
    import csv as _csv
    agent = Agent(db)
    cases = list(_csv.DictReader(open(DATASET / "sample_marketing_requests.csv", encoding="utf-8")))
    cases += list(_csv.DictReader(open(DATASET / "marketing_requests.csv", encoding="utf-8")))[::7]
    assert len(cases) > 80
    funded = 0
    for case in cases:
        row = agent.solve(case)
        for a in row.allocations:
            ad = db.q("SELECT campaign_id, ad_source FROM ads WHERE ad_id = ?", a["ad_variant_id"])[0]
            funded += 1
            assert ad["ad_source"] == "campaign" and ad["campaign_id"] == case["campaign_id"], (case["case_id"], a)
    assert funded > 50
