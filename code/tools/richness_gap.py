"""Where are the worked plans richer than our rows? Compares sample_output.csv with output_sample.csv per column.
Usage: python3 -I code/tools/richness_gap.py [--write code/evaluation/richness_gap.md]
Element detectors are regexes over sentences; they are the same for both sides, so the table is a like-for-like count."""
from __future__ import annotations

import csv
import json
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SENT = re.compile(r"(?<=[.!?])\s+")
MONEY = re.compile(r"\$\d")
# element -> sentence-level detector. A case "has" an element when any sentence matches.
ELEMENTS = {
    "binding_constraint": re.compile(r"\b(cap|caps|binds?|binding|room|ceiling|up to|at most|shared cap|limit of \$|booking limit)\b", re.I),
    "runner_up_and_why_lost": re.compile(r"\b(cheaper|but|misses|missed|fails|failed|loses|lost|not funded|instead|rather than|outside the)\b", re.I),
    "pending_and_what_would_change": re.compile(r"\b(pending|arrives?|settles?|clears?|cleared|reports? on|not yet|tomorrow|would still|even if|if .{0,40}(clears|settles|passes|fails))\b", re.I),
    "why_unallocated": re.compile(r"\b(unallocated|unspent|left over|leave|leaves|stays|keep \$|no further|nothing else|balance|remaining)\b", re.I),
    "direct_answer": re.compile(r"^(Use|Book|Fund|Keep|Put|Split|Count|Do not|Don.t|Leave|Spend|Choose|Pick|Run|Renew|Start|Stop|Move|Hold|Buy|Allocate|Give|Send|Skip|No\b|Yes\b)", re.I),
    "test_or_creative_next_step": re.compile(r"\b(test|try|opener|opening|shot|copy|creative|brief|headline|image|swap|replace|rewrite|variant)\b", re.I),
}
FIXED_BOILERPLATE = [
    re.compile(r"Results still pending at the cutoff cannot change today's booking\."),
    re.compile(r"stays unallocated because no further passing placement has room"),
    re.compile(r"is reported with both arms in comparisons_json"),
]


def rows(p: Path) -> dict[str, dict]:
    return {r["case_id"]: r for r in csv.DictReader(open(p, encoding="utf-8", newline=""))}


def elements(text: str) -> dict[str, bool]:
    sents = [s for s in SENT.split(text.strip()) if s]
    return {k: any(rx.search(s) for s in sents) for k, rx in ELEMENTS.items()}


def finding_features(c: dict) -> dict[str, bool]:
    f = c.get("finding") or ""
    return {"both_arms_dollar_figures": len(MONEY.findall(f)) >= 2, "limit_status_per_arm": len(re.findall(r"limit|passed|missed|met\b|failed", f, re.I)) >= 2,
            "what_changed_named": bool(c.get("varied")), "conclusion_level": bool(re.search(r"evidence level|isolated|supported|descriptive|attribut", f, re.I)) or c.get("status") == "proposed"}


def _rationale_section(gold, ours, ids, out, gaps) -> None:
    """Rationale length, element coverage and boilerplate."""
    tl, ol = [len(gold[c]["rationale"]) for c in ids], [len(ours[c]["rationale"]) for c in ids]
    ts, os_ = [len(SENT.split(gold[c]["rationale"])) for c in ids], [len(SENT.split(ours[c]["rationale"])) for c in ids]
    out += ["## Rationale", "", f"Length (chars) median theirs {statistics.median(tl):.0f} vs ours {statistics.median(ol):.0f}; "
            f"mean {statistics.mean(tl):.0f} vs {statistics.mean(ol):.0f}. Sentences per rationale: theirs {statistics.mean(ts):.1f}, ours {statistics.mean(os_):.1f}.", "",
            "| element | theirs % | ours % | gap (pp) |", "|---|---|---|---|"]
    for k in ELEMENTS:
        t = sum(elements(gold[c]["rationale"])[k] for c in ids) / len(ids) * 100
        o = sum(elements(ours[c]["rationale"])[k] for c in ids) / len(ids) * 100
        gaps.append((t - o, k, t, o))
        out.append(f"| {k} | {t:.0f} | {o:.0f} | {t - o:+.0f} |")
    bp = [sum(1 for rx in FIXED_BOILERPLATE if rx.search(ours[c]["rationale"])) for c in ids]
    pend_wrong = sum(1 for c in ids if "Results still pending" in ours[c]["rationale"] and "pending" not in ours[c]["decision_metrics_json"])
    out += ["", f"Boilerplate sentences in our rationales: {sum(bp)} across {sum(1 for b in bp if b)} of {len(ids)} cases "
            f"(theirs: {sum(1 for c in ids for rx in FIXED_BOILERPLATE if rx.search(gold[c]['rationale']))}). "
            f"'Results still pending...' appears in {sum(1 for c in ids if 'Results still pending' in ours[c]['rationale'])} of ours "
            f"although {pend_wrong} of those rows list no pending metric.", ""]
    # direct answer first: does the first sentence answer (decision verb or no cell-by-cell listing)?
    first_dir_t = sum(bool(ELEMENTS['direct_answer'].search(SENT.split(gold[c]['rationale'])[0])) for c in ids) / len(ids) * 100
    first_dir_o = sum(bool(ELEMENTS['direct_answer'].search(SENT.split(ours[c]['rationale'])[0])) for c in ids) / len(ids) * 100
    out += [f"First sentence is a direct decision/answer: theirs {first_dir_t:.0f}% vs ours {first_dir_o:.0f}%.", ""]


def _comparisons_section(gold, ours, ids, out, gaps) -> None:
    """Analyzed-finding and proposed-test feature coverage."""
    out += ["## Comparisons", ""]
    cnt_t = sum(len(json.loads(gold[c]["comparisons_json"])) for c in ids)
    cnt_o = sum(len(json.loads(ours[c]["comparisons_json"])) for c in ids)
    missing = [c for c in ids if len(json.loads(gold[c]["comparisons_json"])) > len(json.loads(ours[c]["comparisons_json"]))]
    out += [f"Entries: theirs {cnt_t}, ours {cnt_o}. Cases where we have fewer: {', '.join(missing) or 'none'}.", "",
            "| analyzed-finding feature | theirs % | ours % |", "|---|---|---|"]
    an_t = [x for c in ids for x in json.loads(gold[c]["comparisons_json"]) if x["status"] == "analyzed"]
    an_o = [x for c in ids for x in json.loads(ours[c]["comparisons_json"]) if x["status"] == "analyzed"]
    for k in finding_features({}):
        t = sum(finding_features(x)[k] for x in an_t) / max(1, len(an_t)) * 100
        o = sum(finding_features(x)[k] for x in an_o) / max(1, len(an_o)) * 100
        out.append(f"| {k} | {t:.0f} | {o:.0f} |")
        gaps.append((t - o, "comparison:" + k, t, o))
    pr_t = [x for c in ids for x in json.loads(gold[c]["comparisons_json"]) if x["status"] == "proposed"]
    pr_o = [x for c in ids for x in json.loads(ours[c]["comparisons_json"]) if x["status"] == "proposed"]
    out += ["", "| proposed-test feature | theirs % | ours % |", "|---|---|---|"]
    feats = {"decision_rule": lambda x: bool(x.get("decision_rule")), "arm_names": lambda x: len(x.get("arms") or []) == 2,
             "one_varied_element": lambda x: len(x.get("varied") or []) == 1, "held_fixed": lambda x: len(x.get("held_fixed") or []) >= 3}
    for k, fn in feats.items():
        t = sum(fn(x) for x in pr_t) / max(1, len(pr_t)) * 100
        o = sum(fn(x) for x in pr_o) / max(1, len(pr_o)) * 100
        out.append(f"| {k} | {t:.0f} | {o:.0f} |")
        gaps.append((t - o, "proposed:" + k, t, o))
    out.append(f"\nProposed tests: theirs {len(pr_t)}, ours {len(pr_o)}.")


def _creative_section(gold, ours, ids, out, gaps) -> None:
    """Creative recommendation field coverage."""
    out += ["", "## Creative recommendations", ""]
    cr_t = [x for c in ids for x in json.loads(gold[c]["creative_recommendations_json"])]
    cr_o = [x for c in ids for x in json.loads(ours[c]["creative_recommendations_json"])]
    out += [f"Entries: theirs {len(cr_t)}, ours {len(cr_o)}.", "", "| field | theirs % | ours % |", "|---|---|---|"]
    for k in ("element", "proposed_change", "reference", "reason", "source_id"):
        t = sum(bool(x.get(k)) for x in cr_t) / max(1, len(cr_t)) * 100
        o = sum(bool(x.get(k)) for x in cr_o) / max(1, len(cr_o)) * 100
        out.append(f"| {k} | {t:.0f} | {o:.0f} |")
    metric_rx = re.compile(r"\d.*(click|per 100|order|outcome|playback|download|claim)|(click|per 100|order|outcome|playback|download|claim).*\d", re.I)
    t = sum(bool(metric_rx.search(x.get("reason") or "")) for x in cr_t) / max(1, len(cr_t)) * 100
    o = sum(bool(metric_rx.search(x.get("reason") or "")) for x in cr_o) / max(1, len(cr_o)) * 100
    out += [f"| reason ties to a measured number | {t:.0f} | {o:.0f} |"]


def _refs_section(gold, ours, ids, out, gaps) -> None:
    """Evidence-ref richness."""
    out += ["", "## Evidence refs", ""]
    ev_t = [x for c in ids for x in json.loads(gold[c]["evidence_refs_json"])]
    ev_o = [x for c in ids for x in json.loads(ours[c]["evidence_refs_json"])]
    out += ["| measure | theirs | ours |", "|---|---|---|",
            f"| refs per case | {len(ev_t) / len(ids):.1f} | {len(ev_o) / len(ids):.1f} |",
            f"| mean detail length (chars) | {statistics.mean(len(x['detail']) for x in ev_t):.0f} | {statistics.mean(len(x['detail']) for x in ev_o):.0f} |",
            f"| details stating a number or amount % | {sum(bool(re.search(r'\d', x['detail'])) for x in ev_t) / len(ev_t) * 100:.0f} | "
            f"{sum(bool(re.search(r'\d', x['detail'])) for x in ev_o) / len(ev_o) * 100:.0f} |",
            f"| details naming what the fact shows (a verb or result word) % | "
            f"{sum(bool(re.search(r'produced|reported|spent|missed|passed|limit|cost|delivered|failed', x['detail'], re.I)) for x in ev_t) / len(ev_t) * 100:.0f} | "
            f"{sum(bool(re.search(r'produced|reported|spent|missed|passed|limit|cost|delivered|failed', x['detail'], re.I)) for x in ev_o) / len(ev_o) * 100:.0f} |"]


def main() -> int:
    gold, ours = rows(ROOT / "dataset" / "sample_output.csv"), rows(ROOT / "output_sample.csv")
    ids = sorted(gold)
    out = ["# Richness gap: worked plans vs ours (37 sample cases)", ""]
    gaps: list = []
    for section in (_rationale_section, _comparisons_section, _creative_section, _refs_section):
        section(gold, ours, ids, out, gaps)
    top = sorted(gaps, reverse=True)[:5]
    out += ["", "## Top 5 gaps (theirs minus ours, percentage points)", "", "| rank | element | theirs % | ours % | gap |", "|---|---|---|---|---|"]
    out += [f"| {i + 1} | {k} | {t:.0f} | {o:.0f} | {g:+.0f} |" for i, (g, k, t, o) in enumerate(top)]
    text = "\n".join(out) + "\n"
    if "--write" in sys.argv:
        Path(sys.argv[sys.argv.index("--write") + 1]).write_text(text, encoding="utf-8")
    print(text)
    return 0




if __name__ == "__main__":
    raise SystemExit(main())
