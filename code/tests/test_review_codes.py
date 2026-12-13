"""REQ-V9: the evaluator marks rows that rest on model judgement or a documented gap as WARN with a reason code, from the run's trace."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evaluation"))
import review_codes  # noqa: E402

FUNDED = {"allocations_json": '[{"ad_variant_id":"ad_1","scope":{"scope_id":"s1"},"allocation_usd":50}]'}
EMPTY = {"allocations_json": "[]"}


def _trace(fit="none", parse="agreed", cap=False, fits=None):
    return {"fit": {"status": fit, "fits": fits or {}}, "parse": {"status": parse}, "investigation": {"cap_hit": cap}}


def test_no_code_for_a_plain_row():
    assert review_codes.codes("c1", FUNDED, _trace(), {}) == []


def test_fit_judged_row_gets_w_fit_and_names_the_candidates():
    t = _trace(fit="ok", fits={"ad_1": {"fits": True}, "ad_2": {"fits": False}})
    out = review_codes.codes("c1", FUNDED, t, {})
    assert [c for c, _ in out] == ["W-FIT"] and "2 candidate" in out[0][1]


def test_fit_row_that_books_nothing_gets_the_nospend_code_only():
    out = review_codes.codes("c1", EMPTY, _trace(fit="ok", fits={"ad_1": {"fits": False}}), {})
    assert [c for c, _ in out] == ["W-FIT-NOSPEND"]


def test_cap_hit_and_resolved_parse_get_their_codes():
    out = review_codes.codes("c1", FUNDED, _trace(parse="resolved", cap=True), {})
    assert sorted(c for c, _ in out) == ["W-CAP", "W-PARSE"]


def test_known_gap_comes_from_the_data_file_not_the_code():
    out = review_codes.codes("c9", FUNDED, _trace(), {"c9": {"ex": "EX-X", "why": "an invented gap"}})
    assert out == [("W-GAP", "EX-X: an invented gap")]


def test_missing_trace_gives_no_trace_derived_code():
    assert review_codes.codes("c1", FUNDED, None, {}) == []


def test_combine_upgrades_pass_to_warn_but_never_hides_a_fail():
    assert review_codes.combine("PASS", ["ok"], [("W-CAP", "hit")]) == ("WARN", ["W-CAP: hit", "ok"])
    assert review_codes.combine("FAIL", ["bad"], [("W-CAP", "hit")])[0] == "FAIL"
    assert review_codes.combine("PASS", ["ok"], []) == ("PASS", ["ok"])


def test_summary_counts_codes_and_explains_warn():
    md = "\n".join(review_codes.summary([("c1", "WARN", ["W-FIT: x"]), ("c2", "WARN", ["W-FIT: y", "W-CAP: z"]), ("c3", "PASS", ["ok"])]))
    assert "W-FIT 2" in md and "W-CAP 1" in md and "rests on model judgement" in md


def test_fit_row_reports_how_many_runs_agreed():
    t = _trace(fit="ok", fits={"ad_1": {"fits": True}})
    t["fit"]["votes"] = [["ad_1"], ["ad_1"], []]
    out = review_codes.codes("c1", FUNDED, t, {})
    assert "2 of 3 runs agreed" in out[0][1]
    t["fit"]["votes"] = [["ad_1"], ["ad_1"], ["ad_1"]]
    assert "3 of 3 runs agreed" in review_codes.codes("c1", FUNDED, t, {})[0][1]


def test_unstable_fit_vote_gets_its_own_code():
    t = _trace(fit="unstable", fits={"ad_1": {"fits": False}})
    t["fit"]["votes"] = [["ad_1"], [], ["ad_1"]]
    out = review_codes.codes("c1", EMPTY, t, {})
    assert [c for c, _ in out] == ["W-FIT-UNSTABLE"] and "not stable" in out[0][1]
