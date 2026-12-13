"""One hand-calculated case per remaining rule family. Expected values were worked out from the raw records
and the request text before running the code."""
import csv

import pytest

from letscook.agent import Agent
from letscook.db import DATASET as DS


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
    from letscook.comparisons import PROPOSE_ASK as P
    assert not P.search("Can we use New Balance to set an engagement target for the next creative test? Which spend makes sense?")
    assert not P.search("Can the team apply the proposed creative edit before the next flight?")
    assert not P.search("Can we use Best Buy for the next spend? Suggest one idea from the peer creative.")
    assert not P.search("Suggest one wording change if we test this placement later.")
    assert P.search("Draft a controlled test of the sentence about verification.")
    assert P.search("Tell us whether the balance can buy the model-check opening test.")
    assert P.search("What A/B test would show whether leading with compatibility helps?")


def test_copy_sentence_focus_ordinal_and_synonyms():
    from letscook.creative import pick_sentence
    copy = "Try the release-notes workflow in the app. Run the assigned steps and check the result in your practice organization."
    assert pick_sentence(copy, "Draft a controlled test of the sentence about verification.").startswith("Run the assigned steps")
    assert pick_sentence(copy, "Rewrite the first sentence.") == "Try the release-notes workflow in the app."
    assert pick_sentence(copy, "sketch the two-arm verification-message test").startswith("Run the assigned steps")
    assert pick_sentence(copy, "anything").strip() in copy  # always an exact substring


def test_peer_idea_is_taken_from_the_peer_copy():
    from letscook.creative import peer_idea
    copy = "Prices too good to scroll away. Shop your favourite items starting at just Rs.99. Easy returns"
    idea, detail = peer_idea(copy, "Shop now")
    assert detail in copy and "concrete offer" in idea and "Rs.99" in detail
    idea2, detail2 = peer_idea("The world's clearest open-ear earbuds for calls.", "Shop now")
    assert detail2 in "The world's clearest open-ear earbuds for calls." and "product claim" in idea2
    idea3, detail3 = peer_idea("Plain words here", "Shop now")
    assert detail3 == "Plain words here" or detail3 == "Shop now"


def test_testable_sentence_names_ad_and_measured_result():
    from letscook.creative import testable_sentence
    case = {"question": "write a testable sentence", "secondary_metric": "starter_review_test_failure_rate",
            "secondary_operator": "<=", "secondary_limit_pct": "16", "objective": "cost_per_outcome", "success_event": "x_y"}
    recs, _ = testable_sentence(case, "ad_9", "scope_1", {"pv": 3.62, "pstatus": "confirmed", "rate": 5.88, "outcomes": 16,
                                                           "sources": ["delivery_1"]}, 71)
    s = recs[0]["proposed_change"]
    assert "ad_9" in s and "$3.62" in s and "5.88%" in s and recs[0]["source_id"] == "delivery_1"
    assert testable_sentence(dict(case, question="no ask"), "ad_9", "scope_1", {"pv": 1, "pstatus": "confirmed"}, 1) == ([], [])


# ---- REQ-C-ISO: "isolated attribution" is verified from the arms' ads, never taken from the data's changed_element note ----
def _level(row) -> str:
    return next(c for c in row.comparisons if c["status"] == "analyzed")["finding"].split("Evidence level: ")[1].split(".")[0]


def test_isolated_needs_one_catalog_difference_playback_window_only(agent):
    # ab-test_71: same ad copy, CTA and media file; the arms play different parts of the clip (400-4400 vs 31700-35800 ms)
    assert _level(agent.solve(case("case_71"))) == "isolated attribution"


def test_two_catalog_differences_are_not_isolated(agent):
    # case_80: ad copy AND CTA differ between the arms (the data's note names only the CTA)
    a = next(c for c in agent.solve(case("case_80")).comparisons if c["status"] == "analyzed")
    assert "supported comparison" in a["finding"] and "isolated attribution" not in a["finding"]
    assert a["varied"] == ["ad copy", "CTA label"]
    assert "cannot be credited to a single element" in a["finding"]


def test_note_that_admits_a_cta_difference_is_not_isolated(agent):
    # case_246: CTA and media file differ; case_127: CTA and playback window differ; the note itself says "also reports a CTA difference"
    for cid in ("case_246", "case_127"):
        assert _level(agent.solve(case(cid))) == "supported comparison", cid


def test_language_branch_does_not_force_isolated_when_cta_also_differs(agent):
    # case_641: Telugu vs English copy, but the CTA also changed
    a = next(c for c in agent.solve(case("case_641")).comparisons if c["status"] == "analyzed")
    assert "isolated attribution" not in a["finding"]


def test_invented_second_change_drops_isolation(tmp_path):
    # invented: give arm_02's ad a different CTA than arm_01's on an otherwise single-change comparison (case_71)
    from tests.adversarial.helpers import mutated_db, solve
    row = case("case_71")
    db = mutated_db(tmp_path)
    ids = [r["ad_id"] for r in db.q("SELECT d.ad_id FROM ab_tests a JOIN delivery_report d ON d.delivery_id=a.delivery_id "
                              "WHERE a.comparison_id='ab-test_71' ORDER BY a.arm_id")]
    db = mutated_db(tmp_path, f"UPDATE ads SET cta='Invented new button' WHERE ad_id='{ids[1]}'")
    assert _level(solve(db, row)) == "supported comparison"


# ---- REQ-C-CITE: a comparison the row analyzes is itself a cited source (problem_statement.md: "reports, comparisons, or creatives used") ----
def test_analyzed_comparison_id_is_cited_in_evidence_refs(agent):
    # worked plans cite the ab-test id (case_01 "ab-test_01", case_32 "ab-test_32"); ours named it in comparisons_json only
    for cid in ("case_71", "case_80", "case_126"):
        row = agent.solve(case(cid))
        cmp_ids = [c["comparison_id"] for c in row.comparisons if c["status"] == "analyzed"]
        assert cmp_ids, cid
        refs = {r["source_id"]: r["detail"] for r in row.evidence_refs}
        for cmp_id in cmp_ids:
            assert cmp_id in refs and refs[cmp_id], (cid, cmp_id)


def test_proposed_test_has_no_comparison_ref(agent):
    # a proposed test has comparison_id null; nothing may be cited for it
    row = agent.solve(case("case_121"))
    assert all(c["comparison_id"] is None for c in row.comparisons) and not any(r["source_id"].startswith("ab-test") for r in row.evidence_refs)


# ---- REQ-C-SPLIT: a changed-element note that names several elements is reported as several varied elements (invented text) ----
def test_two_changed_elements_are_listed_separately():
    from letscook import comparisons as C
    rows = [{"changed_element": "Arm B has a new look. The hero photo changed in both background colour and button shape."}]
    assert C._varied(rows) == ["background colour", "button shape"]


def test_one_changed_element_stays_one_entry():
    from letscook import comparisons as C
    rows = [{"changed_element": "The headline wording changed."}]
    assert len(C._varied(rows)) == 1 and "headline wording" in C._varied(rows)[0]
