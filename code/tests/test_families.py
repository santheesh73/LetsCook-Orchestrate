"""One hand-calculated case per remaining rule family. Expected values were worked out from the raw records
and the request text before running the code."""
import csv

import pytest

from proofplan.agent import Agent
from proofplan.db import DATASET as DS


@pytest.fixture(scope="module")
def agent():
    return Agent()


def case(cid, f="marketing_requests.csv"):
    with open(DS / f, encoding="utf-8", newline="") as fh:
        return next(r for r in csv.DictReader(fh) if r["case_id"] == cid)


def test_worst_case_meets_limit_exactly(agent):
    # 0 failures + 2 unresolved over 100 = 2% worst case, limit 2% (inclusive) -> fund; 2 more failures tolerable
    r = agent.solve(case("case_642"))
    assert r.allocations and "worst-case rate is 2% of 100, which meets the 2% limit" in r.rationale
    assert "tolerate 2 more failures" in r.rationale


def test_worst_case_misses_limit_leaves_budget(agent):
    # 1 failure + 2 unresolved over 100 = 3% > 2% limit -> nothing funded, 1 more failure tolerable
    r = agent.solve(case("case_643"))
    assert r.allocations == [] and r.unallocated_budget_usd == float(case("case_643")["budget_usd"])
    assert "worst-case rate is 3% of 100, which misses the 2% limit" in r.rationale
    assert "tolerate 1 more failure." in r.rationale


def test_language_matched_translation_isolated(agent):
    # Telugu copy on a te-IN audience; $706.79/98 = 7.21 vs $706.79/196 = 3.61 per order
    r = agent.solve(case("case_640"))
    a = next(c for c in r.comparisons if c["status"] == "analyzed")
    assert "$7.21 per outcome" in a["finding"] and "$3.61 per outcome" in a["finding"]
    assert "Copy language matches the audience language setting" in a["finding"]
    assert "isolated attribution" in a["finding"]


def test_language_mismatch_blocks_translation_credit(agent):
    # Telugu copy shown to an en-IN audience: $509.04/69 = 7.38 and $509.04/93 = 5.47, no isolated claim
    r = agent.solve(case("case_388"))
    a = next(c for c in r.comparisons if c["status"] == "analyzed")
    assert "$7.38 per outcome" in a["finding"] and "$5.47 per outcome" in a["finding"]
    assert "isolated attribution" not in a["finding"] and "cannot be credited to the translation" in a["finding"]


def test_peer_idea_cites_exact_copy_and_is_not_a_benchmark_claim(agent):
    r = agent.solve(case("case_68"))
    rec = next(x for x in r.creative_recommendations if x["element"] == "peer-inspired idea")
    assert rec["ad_variant_id"] is None and rec["reference"].startswith("Take up to 40% off")
    assert "context only" in rec["reason"]


def test_creative_brief_entry(agent):
    r = agent.solve(case("case_275"))
    rec = next(x for x in r.creative_recommendations if x["element"] == "new creative brief")
    assert rec["ad_variant_id"] is None and "Greater London" in rec["proposed_change"]


def test_pending_secondary_is_null_not_zero(agent):
    r = agent.solve(case("case_01", "sample_marketing_requests.csv"))
    m = next(x for x in r.decision_metrics if x["ad_variant_id"] == "ad_12" and x["scope"]["scope_id"] == "scope_29")
    assert m["secondary"]["status"] == "pending" and m["secondary"]["value"] is None
    assert m["secondary"]["meets_limit"] is None


def test_ge_limit_tie_is_inclusive(agent):
    # >= 80: counts must give exactly 80% (checked with integers); the cell passes and is funded
    c = case("case_349")
    r = agent.solve(c)
    m = next(x for x in r.decision_metrics if x["secondary"]["value"] == 80.0)
    assert c["secondary_operator"] == ">=" and m["secondary"]["meets_limit"] is True
    assert (m["ad_variant_id"], m["scope"]["scope_id"]) in {(a["ad_variant_id"], a["scope"]["scope_id"]) for a in r.allocations}


# ---- Fix Round 1 / A3: asks answered specifically --------------------------------------------------
def test_propose_ask_only_when_a_test_is_requested():
    from proofplan.comparisons import PROPOSE_ASK as P
    assert not P.search("Can we use New Balance to set an engagement target for the next creative test? Which spend makes sense?")
    assert not P.search("Can the team apply the proposed creative edit before the next flight?")
    assert not P.search("Can we use Best Buy for the next spend? Suggest one idea from the peer creative.")
    assert not P.search("Suggest one wording change if we test this placement later.")
    assert P.search("Draft a controlled test of the sentence about verification.")
    assert P.search("Tell us whether the balance can buy the model-check opening test.")
    assert P.search("What A/B test would show whether leading with compatibility helps?")


def test_copy_sentence_focus_ordinal_and_synonyms():
    from proofplan.creative import pick_sentence
    copy = "Try the release-notes workflow in the app. Run the assigned steps and check the result in your practice organization."
    assert pick_sentence(copy, "Draft a controlled test of the sentence about verification.").startswith("Run the assigned steps")
    assert pick_sentence(copy, "Rewrite the first sentence.") == "Try the release-notes workflow in the app."
    assert pick_sentence(copy, "sketch the two-arm verification-message test").startswith("Run the assigned steps")
    assert pick_sentence(copy, "anything").strip() in copy  # always an exact substring


def test_peer_idea_is_taken_from_the_peer_copy():
    from proofplan.creative import peer_idea
    copy = "Prices too good to scroll away. Shop your favourite items starting at just Rs.99. Easy returns"
    idea, detail = peer_idea(copy, "Shop now")
    assert detail in copy and "concrete offer" in idea and "Rs.99" in detail
    idea2, detail2 = peer_idea("The world's clearest open-ear earbuds for calls.", "Shop now")
    assert detail2 in "The world's clearest open-ear earbuds for calls." and "product claim" in idea2
    idea3, detail3 = peer_idea("Plain words here", "Shop now")
    assert detail3 == "Plain words here" or detail3 == "Shop now"


def test_testable_sentence_names_ad_and_measured_result():
    from proofplan.creative import testable_sentence
    case = {"question": "write a testable sentence", "secondary_metric": "starter_review_test_failure_rate",
            "secondary_operator": "<=", "secondary_limit_pct": "16", "objective": "cost_per_outcome", "success_event": "x_y"}
    recs, _ = testable_sentence(case, "ad_9", "scope_1", {"pv": 3.62, "pstatus": "confirmed", "rate": 5.88, "outcomes": 16,
                                                           "sources": ["delivery_1"]}, 71)
    s = recs[0]["proposed_change"]
    assert "ad_9" in s and "$3.62" in s and "5.88%" in s and recs[0]["source_id"] == "delivery_1"
    assert testable_sentence(dict(case, question="no ask"), "ad_9", "scope_1", {"pv": 1, "pstatus": "confirmed"}, 1) == ([], [])
