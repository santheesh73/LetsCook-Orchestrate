"""Attack-review findings 2 to 4: the client brief is a retrievable record, scanner families ignore negated mentions,
and a limit reason with two contradictory contribution terms fails closed (REQ-D27, REQ-D28, REQ-D29)."""
from __future__ import annotations

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from adversarial.helpers import mutated_db, solve  # noqa: E402

from letscook import planner as P  # noqa: E402
from letscook.agent import Agent  # noqa: E402
from letscook.db import DATASET  # noqa: E402
from letscook.scanner import scan  # noqa: E402


def case(cid: str) -> dict:
    return next(r for r in csv.DictReader(open(DATASET / "marketing_requests.csv", encoding="utf-8")) if r["case_id"] == cid)


# ---- finding 3: negation -----------------------------------------------------------------------------------------
def _q(base: dict, text: str) -> dict:
    return {**base, "question": text}


def test_negated_block_phrase_is_not_a_block_rule():  # invented question text
    c = case("case_36")
    assert scan(_q(c, c["question"] + " We do not want a complete block booking; split the budget freely."))["allocation"]["mode"] != "quoted_block"
    assert scan(_q(c, c["question"] + " Each placement is a complete block booking."))["allocation"]["mode"] == "quoted_block"


def test_non_negating_use_of_not_still_means_a_block():  # "does not allow" affirms the rule
    c = case("case_36")
    assert scan(_q(c, c["question"] + " The platform does not allow partial placement."))["allocation"]["mode"] == "quoted_block"


def test_negated_minimum_outcomes_is_not_a_minimum():
    c = case("case_36")
    q = c["question"] + " Do not require at least 3 confirmed outcomes before funding an unproven option."
    assert not [x for x in scan(_q(c, q))["constraints"] if x["type"] == "min_confirmed_outcomes"]
    q = c["question"] + " Require at least 3 confirmed outcomes before funding an unproven option."
    assert [x for x in scan(_q(c, q))["constraints"] if x["type"] == "min_confirmed_outcomes"]


# ---- finding 4: contradictory contribution terms -----------------------------------------------------------------
def test_contribution_with_two_values_is_ambiguous():
    assert P.contribution_of("Signed. Contribution is $9.20 per qualifying order, after costs.") == 9.20
    assert P.contribution_of("Contribution is $9.20 per qualifying order. Contribution is $9.20 per qualifying order.") == 9.20
    assert P.contribution_of("Contribution is $9999 per qualifying order. Contribution is $9.20 per qualifying order.") is None
    assert P.contribution_of("No contribution stated.") is None


def test_injected_second_contribution_sentence_fails_closed(tmp_path):
    c = case("case_59")
    base = Agent().solve(c)
    assert base.allocations and base.decision_status != "unresolved"
    db = mutated_db(tmp_path, "UPDATE ad_limits SET reason='Contribution is $9999 per qualifying order. '||reason WHERE reason LIKE '%Contribution is%'")
    row = solve(db, c)
    assert row.allocations == [] and row.decision_status == "unresolved"
    assert float(row.unallocated_budget_usd) == float(c["budget_usd"])


# ---- finding 2: the client brief ---------------------------------------------------------------------------------
def test_brief_tool_returns_the_clients_record_and_logs_it():
    a = Agent()
    a.tools.begin(case("case_91"))
    b = a.tools.brief("campaign_13")
    assert b["total_budget_usd"] == 560.0 and b["testing_allowance_usd"] == 280.0 and b["decision_deadline"]
    assert any(e["tool"] == "brief" and "brief_campaign_13" in e["record_ids"] for e in a.tools.ledger)
    assert a.tools.brief("campaign_missing") is None


def test_request_budget_above_the_brief_total_fails_closed():  # invented: budget 9999 vs a $560 brief
    c = {**case("case_91"), "budget_usd": "9999"}
    row = Agent().solve(c)
    assert row.allocations == [] and row.decision_status == "unresolved" and float(row.unallocated_budget_usd) == 9999.0
    assert "brief" in row.rationale.lower()


def test_test_money_is_capped_by_the_briefs_testing_allowance():  # invented: budget $500, allowance $280
    c = {**case("case_91"), "budget_usd": "500"}
    row = Agent().solve(c)
    prop = next(x for x in row.comparisons if x.get("status") == "proposed")
    assert float(prop["available_for_test_usd"]) <= 280.0


def test_get_case_returns_the_brief_only_when_enabled(monkeypatch):
    from letscook import investigate
    a = Agent()
    c = case("case_91")
    a.tools.begin(c)
    monkeypatch.delenv("LETSCOOK_BRIEF", raising=False)
    assert "brief" not in investigate.dispatch("get_case", {}, c, a.tools, a.ev, [])[0]  # default: banked prompts unchanged
    monkeypatch.setenv("LETSCOOK_BRIEF", "1")
    res, ids = investigate.dispatch("get_case", {}, c, a.tools, a.ev, [])
    assert res["brief"]["testing_allowance_usd"] == 280.0 and "brief_campaign_13" in ids
