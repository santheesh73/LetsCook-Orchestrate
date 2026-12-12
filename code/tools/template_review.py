"""Write evaluation/template_review.md: the top-100 request templates with the fragment the pipeline derives from each,
for human review. Pure code, no model. Run: python3 code/tools/template_review.py"""
import json
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
from letscook.adapter import load_registry  # noqa: E402

# what each family contributes to the contract / output (kept in step with scanner.py, comparisons.py, creative.py)
FRAGMENT = {
    "min_confirmed_outcomes": "constraint {type: min_confirmed_outcomes, operator: >=, value: <N>, scope: candidate}",
    "settled_secondary": "constraint {use settled secondary report; compare unrounded, inclusive}",
    "fill_available_room": "allocation {fill every passing cell up to its cap, in unit-cost order}",
    "outcome_definition": "definition: restates success_event (no rule emitted)",
    "client_need": "context/ask: client need (no numeric rule emitted)",
    "no_new_reports": "context: assume no further reports arrive after the cutoff",
    "menu": "allocation {mode: menu; options, exclusions and portfolio limit parsed by menu.py}",
    "net_value_reservation": "allocation {mode: quoted_block; net = floor(price x outcomes / spend) x (contribution - incentive) - price}",
    "quoted_block": "allocation {mode: quoted_block; full blocks only, floor projection}",
    "test_price": "test {price per arm, one-time fee; cost = 2 x price + fee}",
    "test": "ask {propose or analyse an A/B test; proposed only when a drafting verb or cost check is in the sentence}",
    "video_opening": "ask {video opening recommendation from segment CTA clicks per 100 playbacks, exact timestamps}",
    "peer": "ask {one concrete idea from a named peer ad, comparable verdict}",
    "language": "ask {catalog copy script vs scope language}",
    "creative_brief": "ask {creative brief entry}",
    "tolerance": "ask {best/worst-case rate and tolerable additional failures}",
    "ineligible_explain": "ask {state why a placement is not funded}",
    "limit": "constraint {secondary limit / cap wording}",
    "open_ask": "ask {answered from the rationale and metrics; no calculator}",
    None: "UNMAPPED: no family; goes to the residual compiler (or is ignored when no key is present)",
}


def main() -> int:
    reg = load_registry()
    top = sorted(reg.items(), key=lambda kv: (-kv[1]["count"], kv[0]))[:100]
    lines = ["# Template review (top 100 by frequency)", "",
             "Each row is a recurring normalised sentence from the scored questions, the rule family the adapter assigns, "
             "and the fragment the pipeline derives. **Status: awaiting human review** (spot-check by the author is in "
             "`template_review_spotcheck.md`).", "",
             "| # | count | kind | family | template | fragment | status |", "|---|---|---|---|---|---|---|"]
    for i, (t, m) in enumerate(top, 1):
        lines.append(f"| {i} | {m['count']} | {m['kind']} | {m['family']} | {t.replace('|', '/')} | "
                     f"{FRAGMENT.get(m['family'], '?').replace('|', '/')} | {m['status']} |")
    unm = [t for t, m in top if m["family"] is None]
    lines += ["", f"Unmapped templates among the top 100: {len(unm)}."]
    out = CODE / "evaluation" / "template_review.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(top)} templates, {len(unm)} unmapped)")
    json.dump([t for t, _ in top], open("/tmp/audit/top100.json", "w"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
