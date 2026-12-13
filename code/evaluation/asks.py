"""Ask-coverage check (independent of letscook/): every ask family detected in the question must be answered by a
matching field, and nothing is produced for a family the question did not ask for. Own regexes, own logic."""
from __future__ import annotations

import json
import re
from collections import Counter, defaultdict

TEST_NOUN = re.compile(r"\b(?:test|experiment|a/b|comparison|follow-up)\b", re.I)
TEST_ASK = re.compile(r"\b(?:propose|specify|draft|sketch|design|describe|plan|recommend|write|afford|buy|shortfall|"
                      r"room remains?|what (?:a/b )?test|part of the design|rerun|isolate)\b", re.I)
NOT_TEST = re.compile(r"test[- ]mode|test(?:s|ing)? whether|test-?drive|test drive|starter tests?|unit tests?|"
                      r"(?:passes|pass|passed|passing) the tests?", re.I)
EXPLICIT = re.compile(r"design (?:a|an|the) (?:\w+ )?(?:comparison|test|experiment)|what (?:a/b )?test\b|"
                      r"(?:next|follow-up) test need|part of the design|specify the (?:comparison|test)", re.I)
SWITCH = re.compile(r"testable (?:sentence|claim|statement)[^?]{0,260}\bswitch(?:ing)?\b", re.I)  # a stated switch rule asks for a test
PEER = re.compile(r"\bpeer\b|competitor|similar compan", re.I)
TESTABLE = re.compile(r"testable (?:sentence|claim|statement)|claim we can (?:make|test)", re.I)
BRIEF = re.compile(r"\bbrief for (?:one|a|an|the)?\s*(?:new|next)\b|new (?:still-image |video |creative )", re.I)
BLOCK = re.compile(r"complete block|no partial block|full-budget alternative|reservation price|indivisible|partial placement", re.I)
# own copy of the negation guard (the verifier shares no code with letscook/): a block phrase the sentence rules out is not an ask
NEGATED = re.compile(r"\b(?:do(?:es)? not|don'?t|need not|no need to|never)\s+(?:want|need|require|treat|book|insist on|apply)\b[^.;!?]*$", re.I)
WORST = re.compile(r"worst-case", re.I)
ORD = re.compile(r"\b(first|second|third|last)\s+(?:sentence|line)\b", re.I)

COPYCHG = re.compile(r"\b(?:wording|copy|headline|sentence|line|caption)\s+(?:change|edit|tweak|fix)\b|\b(?:rewrite|reword)\b", re.I)
COND = re.compile(r"recommend a follow-up creative test for (ad_\d+) only if the current cohort has a settled count of zero", re.I)
FAMILIES = ["conditional_test", "copy_change", "propose_test", "peer", "testable_sentence", "creative_brief", "block_values", "worst_case", "copy_sentence"]


def asked(case: dict) -> set[str]:
    q = case["question"]
    out: set[str] = set()
    stripped = re.sub(r"best buy", "", NOT_TEST.sub("", q), flags=re.I)
    if EXPLICIT.search(q) or SWITCH.search(q) or any(TEST_NOUN.search(s) and TEST_ASK.search(s) for s in re.split(r"(?<=[.?!])\s+", stripped)):
        out.add("propose_test")
    if PEER.search(q):
        out.add("peer")
    if TESTABLE.search(q):
        out.add("testable_sentence")
    if BRIEF.search(q):
        out.add("creative_brief")
    if any(not NEGATED.search(q[max(q.rfind(c, 0, m.start()) for c in ".!?") + 1:m.start()]) for m in BLOCK.finditer(q)):
        out.add("block_values")
    if WORST.search(q):
        out.add("worst_case")
    if ORD.search(q):
        out.add("copy_sentence")
    if COPYCHG.search(q):
        out.add("copy_change")
    if COND.search(q):
        out.add("conditional_test")
    return out


def _is_copy(c: dict) -> bool:
    """A copy citation: primary copy, a named sentence of the copy, or the CTA label."""
    e = c.get("element") or ""
    return e in ("primary copy", "CTA label") or e.endswith("sentence of the copy")


def _check_propose(case, rec, raw, fam, cmps, crs, proposed, covered, errs) -> None:
    """Proposed test asked <-> present, exactly one with a decision rule."""
    cond_q = COND.search(case["question"]) is not None  # a conditional test is judged by its own rule below
    if "propose_test" in fam and cond_q:
        covered.add("propose_test")
    elif "propose_test" in fam:
        if len(proposed) == 1 and proposed[0].get("decision_rule"):
            covered.add("propose_test")
        else:
            errs.append(f"ask coverage: a proposed test was asked for but {len(proposed)} proposed comparisons with a decision_rule were found")
    elif proposed and not cond_q:
        errs.append("ask coverage: a proposed test was not asked for")


def _check_peer(case, rec, raw, fam, cmps, crs, proposed, covered, errs) -> None:
    """Peer idea names the peer ad, an exact copy detail and a verdict."""
    peers = [c for c in crs if c.get("element") == "peer-inspired idea"]
    if "peer" in fam:
        ok = False
        if len(peers) == 1:
            p = peers[0]
            ad = raw.q("ads", "SELECT * FROM ads WHERE ad_id=?", p.get("source_id", ""))
            ok = bool(ad) and ad[0]["ad_source"] == "peer" and (p.get("reference") or "") in ((ad[0]["ad_copy"] or "") + "\n" + (ad[0]["cta"] or "")) \
                and bool(p.get("reference")) and re.search(r"\bcomparable\b|not comparable", p.get("reason", "")) is not None \
                and p.get("source_id", "") in p.get("reason", "")
        if ok:
            covered.add("peer")
        else:
            errs.append("ask coverage: peer ask needs one entry naming the peer ad, an exact copy detail and a comparability verdict")
    elif peers:
        errs.append("ask coverage: a peer idea was not asked for")


def _check_testable(case, rec, raw, fam, cmps, crs, proposed, covered, errs) -> None:
    """Testable sentence names the funded ad and a measured number."""
    ts = [c for c in crs if c.get("element") == "testable sentence"]
    if "testable_sentence" in fam:
        funded = {a["ad_variant_id"] for a in json.loads(rec["allocations_json"])}
        if len(ts) == 1 and ts[0]["ad_variant_id"] in funded and re.search(r"\d", ts[0]["proposed_change"]) and ts[0].get("source_id"):
            covered.add("testable_sentence")
        elif not funded:
            covered.add("testable_sentence")  # nothing confirmed to state
        else:
            errs.append("ask coverage: a testable sentence naming the funded ad and its measured result is missing")
    elif ts:
        errs.append("ask coverage: a testable sentence was not asked for")


def _check_brief(case, rec, raw, fam, cmps, crs, proposed, covered, errs) -> None:
    """Creative brief present iff asked."""
    briefs = [c for c in crs if c.get("element") == "new creative brief"]
    if "creative_brief" in fam:
        if briefs:
            covered.add("creative_brief")
        else:
            errs.append("ask coverage: creative brief missing")
    elif briefs:
        errs.append("ask coverage: a creative brief was not asked for")


def _check_block(case, rec, raw, fam, cmps, crs, proposed, covered, errs) -> None:
    """Block bookings state every projected outcome."""
    if "block_values" in fam:
        ms = json.loads(rec["decision_metrics_json"])
        blk = [m for m in ms if "projected_outcomes" in m]
        if blk and all(re.search(rf"{re.escape(m['ad_variant_id'])} in {re.escape(m['scope']['scope_id'])}: its \$[\d.]+ block projects "
                                  rf"{m['projected_outcomes']} outcomes", rec["rationale"]) for m in blk):
            covered.add("block_values")
        else:
            errs.append("ask coverage: block bookings must state every block's projected outcomes in decision_metrics and rationale")


def _check_worst(case, rec, raw, fam, cmps, crs, proposed, covered, errs) -> None:
    """Worst-case ask answered in the rationale."""
    if "worst_case" in fam:
        if "worst-case" in rec["rationale"]:
            covered.add("worst_case")
        else:
            errs.append("ask coverage: worst-case ask not answered in the rationale")


def _check_conditional(case, rec, raw, fam, cmps, crs, proposed, covered, errs) -> None:
    """Conditional follow-up test only when the ad is settled at zero."""
    mc = COND.search(case["question"])
    if mc:
        ad = mc.group(1)
        # the current cohort is the ad in the case's eligible scopes (ineligible scopes are evidence only)
        sids = [x["scope_id"] for x in raw.q("case_scopes", "SELECT scope_id FROM case_scopes WHERE case_id=? AND eligible=1 ORDER BY scope_id", case["case_id"])]
        dels = [d for sid in sids for d in raw.q("delivery_report", "SELECT delivery_id FROM delivery_report WHERE scope_id=? AND ad_id=? "
                "AND delivery_date<=? ORDER BY delivery_id", sid, ad, case["as_of"])]
        outs = [raw.outcome(d["delivery_id"], case["success_event"], case["as_of"]) for d in dels]
        settled_zero = bool(outs) and all(o is not None and o["count"] is not None for o in outs) and sum(o["count"] for o in outs) == 0
        if settled_zero:
            if len(proposed) == 1 and ad in json.dumps(proposed[0]):
                covered.add("conditional_test")
            else:
                errs.append(f"ask coverage: {ad} has a settled count of zero, so exactly one follow-up test naming it is required")
        elif proposed:
            errs.append(f"ask coverage: {ad} is not settled at zero, so no follow-up test may be recommended")
        else:
            covered.add("conditional_test")


def _check_copy(case, rec, raw, fam, cmps, crs, proposed, covered, errs) -> None:
    """Copy-change ask, named copy sentence and exact-substring citations."""
    if "copy_change" in fam:
        if any(_is_copy(c) for c in crs):
            covered.add("copy_change")
        else:
            errs.append("ask coverage: a wording change was asked for but no copy recommendation citing the ad's line exists")
    om = ORD.search(case["question"])
    if om and "copy_sentence" in fam:
        # only applies when a copy recommendation cites an ad's copy
        recs = [c for c in crs if _is_copy(c) and c.get("element") != "CTA label"]
        if not recs:
            covered.add("copy_sentence")
        else:
            ad = raw.q("ads", "SELECT * FROM ads WHERE ad_id=?", recs[0].get("source_id", ""))
            sents = [x for x in re.split(r"(?<=[.!?])\s+", (ad[0]["ad_copy"] or "").strip()) if x] if ad else []
            idx = {"first": 0, "second": 1, "third": 2, "last": -1}[om.group(1).lower()]
            if sents and recs[0].get("reference") == sents[idx]:
                covered.add("copy_sentence")
            else:
                errs.append("ask coverage: the cited copy is not the sentence the question names")
    # every copy citation must be an exact substring of the ad's copy or CTA
    for c in crs:
        if _is_copy(c) and c.get("source_id", "").startswith("ad_"):
            ad = raw.q("ads", "SELECT * FROM ads WHERE ad_id=?", c["source_id"])
            if not ad or (c.get("reference") or "") not in ((ad[0]["ad_copy"] or "") + "\n" + (ad[0]["cta"] or "")):
                errs.append("creative citation is not an exact substring of the ad's copy or CTA")


def check(case: dict, rec: dict, raw) -> tuple[set[str], set[str], list[str]]:
    """Returns (families asked, families covered, errors)."""
    fam = asked(case)
    errs: list[str] = []
    covered: set[str] = set()
    cmps = json.loads(rec["comparisons_json"])
    crs = json.loads(rec["creative_recommendations_json"])
    proposed = [c for c in cmps if c.get("status") == "proposed"]
    for part in (_check_propose, _check_peer, _check_testable, _check_brief, _check_block, _check_worst,
                 _check_conditional, _check_copy):
        part(case, rec, raw, fam, cmps, crs, proposed, covered, errs)
    return fam, covered, errs


class Tally:
    def __init__(self):
        self.asked, self.covered = Counter(), Counter()
        self.bad = defaultdict(list)

    def add(self, cid, fam, covered, errs):
        for f in fam:
            self.asked[f] += 1
        for f in covered:
            self.covered[f] += 1
        for e in errs:
            self.bad[e.split(":")[0]].append(cid)

    def table(self) -> list[str]:
        lines = ["| ask family | asked | covered |", "|---|---|---|"]
        lines += [f"| {f} | {self.asked[f]} | {self.covered[f]} |" for f in FAMILIES]
        return lines
