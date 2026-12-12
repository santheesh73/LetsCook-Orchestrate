"""Fill the replay cache for whole-rationale rewording in parallel. Usage: OPENAI_API_KEY=... python3 -I code/tools/warm_wording.py
Pass 1 runs the agent with the model off and records each code-rendered draft; pass 2 rewords unique drafts with a thread pool."""
from __future__ import annotations

import csv
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
os.environ["LETSCOOK_WORDING"] = "1"
from letscook import agent as A  # noqa: E402
from letscook import llm, wording  # noqa: E402
from letscook.db import DATASET  # noqa: E402

DRAFTS: dict[str, tuple] = {}
_orig = wording.refine_rationale


def capture(draft, must_numbers=(), must_tokens=()):
    DRAFTS[draft] = (tuple(must_numbers), tuple(must_tokens))
    return draft


def main() -> int:
    wording.refine_rationale = capture
    ag = A.Agent()
    for name in ("sample_marketing_requests.csv", "marketing_requests.csv"):
        for case in csv.DictReader(open(DATASET / name, encoding="utf-8", newline="")):
            ag.solve(case)
    wording.refine_rationale = _orig

    def one(item):
        d, (nums, toks) = item
        try:
            return _orig(d, nums, toks) != d
        except llm.BudgetExceeded:
            raise

    with ThreadPoolExecutor(max_workers=8) as ex:
        changed = sum(ex.map(one, DRAFTS.items()))
    print(f"{len(DRAFTS)} unique drafts, {changed} reworded and accepted, spent ${llm.spent_usd():.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
