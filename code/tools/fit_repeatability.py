"""Write evaluation/fit_repeatability.md from the shipped run and two cold FIT runs (traces written by `main.py --no-cache --trace-dir`).
Usage: python3 -I code/tools/fit_repeatability.py --run0 /tmp/banked/traces --run1 /tmp/fitcheck/t1 --run2 /tmp/fitcheck/t2 --cases /tmp/fitcheck_cases.txt --paid-calls 152"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load(p: Path) -> dict:
    return {r["case_id"]: r for r in map(json.loads, p.read_text(encoding="utf-8").splitlines()) if r}


def verdict(t: dict) -> tuple:
    f = t["fit"]
    return ("none",) if f["status"] == "none" else (f["status"], *sorted(a for a, v in f["fits"].items() if v["fits"]))


def quotes(t: dict) -> str:
    out = []
    for a, v in sorted(t["fit"].get("fits", {}).items()):
        q = "; ".join(f"{c['facet']}={'ok' if c['ok'] else 'no'}: {c['quote'][:70]!r}" for c in v["checks"])
        out.append(f"{a} {'FITS' if v['fits'] else 'no fit'} ({q})")
    return " | ".join(out) or "no requirement found"


def usage_cost(n_paid: int) -> tuple[float, int]:
    rows = [json.loads(line) for line in (ROOT / "code" / "traces" / "llm_usage.jsonl").read_text(encoding="utf-8").splitlines() if line.strip().startswith("{")]
    paid = [r for r in rows if r.get("stage") == "fit" and not r.get("cached")][-n_paid:]
    return sum(r["cost_usd"] for r in paid), len(paid)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run0", type=Path, required=True, help="traces dir of the shipped run (unzip the banked code.zip)")
    ap.add_argument("--run1", type=Path, required=True)
    ap.add_argument("--run2", type=Path, required=True)
    ap.add_argument("--cases", type=Path, required=True)
    ap.add_argument("--paid-calls", type=int, required=True)
    a = ap.parse_args()
    runs = [load(a.run0 / "scored.jsonl"), load(a.run1 / "scored.jsonl"), load(a.run2 / "scored.jsonl")]
    ids = a.cases.read_text().split(",")
    ok_rows = [c for c in ids if runs[0][c]["fit"]["status"] == "ok"]
    dec = [c for c in ok_rows if 0 < len(verdict(runs[0][c])) - 1 < len(runs[0][c]["fit"]["fits"])]
    same = lambda c, rs: len({verdict(runs[i][c]) for i in rs}) == 1  # noqa: E731
    dis = [c for c in ids if not same(c, (0, 1, 2))]
    cost, n = usage_cost(a.paid_calls)
    L = ["# FIT repeatability (measured)", "",
         "Three judge runs on the 74 requests whose question or signed note carries a creative requirement: run 0 is the shipped run (cached), runs 1 and 2 are cold calls "
         "(`--no-cache`, a copy of the cache, parse and investigate off so only FIT calls the model). A row agrees when every run lets the same set of ads through.", "",
         f"- Agreement over all three runs: **{sum(same(c, (0, 1, 2)) for c in ok_rows)}/{len(ok_rows)}** on the rows with a verified requirement; "
         f"**{sum(same(c, (0, 1, 2)) for c in dec)}/{len(dec)}** on the decisive rows (a model verdict excluded one candidate); "
         f"{sum(same(c, (0, 1, 2)) for c in ids)}/{len(ids)} on all triggered rows.",
         f"- The two cold runs against each other (the unbiased figure, because run 0 was tuned until the known rows came out right): "
         f"{sum(same(c, (1, 2)) for c in ids)}/{len(ids)} triggered rows, {sum(same(c, (1, 2)) for c in ok_rows)}/{len(ok_rows)} verified-requirement rows.",
         f"- Cost of runs 1 and 2: ${cost:.2f} for {n} paid fit calls (source: `code/traces/llm_usage.jsonl`).", "",
         "## Rows where the runs disagree", ""]
    for c in dis:
        L += [f"### {c}", *[f"- run {i}: {verdict(runs[i][c])} - {quotes(runs[i][c])}" for i in range(3)], ""]
    L += ["## Rule applied (FIT_VOTE = 3, `chosen`: odd count for a majority)", "",
          "The row verdict is the majority of the three runs. No majority, or a majority that funds against a minority that says no ad fits, is "
          "unstable: the scope books nothing and the row says \"placement fit not stable across runs\". The votes are cached (`cache_extra=vote1`, `vote2`), "
          "so replay is deterministic. `code/tools/seed_fit_votes.py` copied the two cold responses to those keys; no model call was made to seed them."]
    (ROOT / "code" / "evaluation" / "fit_repeatability.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"agree {len(ids) - len(dis)}/{len(ids)}; disagreeing {dis}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
