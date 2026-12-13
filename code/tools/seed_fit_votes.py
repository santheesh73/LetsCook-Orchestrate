"""Seed the vote runs of the FIT stage into the replay cache from two measured cold runs (evaluation/fit_repeatability.md).
Run 0 is the shipped call (original cache key); vote i copies the response a cold run measured for the same prompt to the key `cache_extra=vote{i}`.
Usage: python3 -I code/tools/seed_fit_votes.py --from /tmp/fitcheck/cache-1 --from /tmp/fitcheck/cache-2   (no model call is made)"""
from __future__ import annotations

import argparse
import csv
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from letscook import fit, llm  # noqa: E402
from letscook.agent import Agent  # noqa: E402
from letscook.db import DATASET  # noqa: E402


def key(system: str, user: str, extra: str) -> str:
    return llm.cache_key(system, user, json.dumps(fit.SCHEMA, sort_keys=True), fit.MODEL, fit.VERSION, extra)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="srcs", action="append", required=True, type=Path)
    ap.add_argument("--input", default="marketing_requests.csv", help="request file name under dataset/ (sample_marketing_requests.csv for the worked plans)")
    a = ap.parse_args()
    agent, seeded, missing = Agent(), 0, 0
    with open(DATASET / a.input, encoding="utf-8", newline="") as fh:
        cases = [r for r in csv.DictReader(fh) if fit.triggers(r["question"])]
    for case in cases:
        grabbed: list[tuple[dict, dict]] = []
        cells = [c for c in agent.ev.cells(case) if c.eligible]
        fit.assess(case, agent.tools, cells, judge=lambda s, d: grabbed.append((s, d)) or {"requirement_found": False, "facets": [], "candidates": []})
        if not grabbed:
            continue
        system, user = fit.prompt(*grabbed[0])
        for i, src in enumerate(a.srcs, start=1):
            have = src / f"{key(system, user, '')}.json"
            if not have.exists():
                missing += 1
                continue
            shutil.copyfile(have, llm.CACHE / f"{key(system, user, f'vote{i}')}.json")
            seeded += 1
    print(f"seeded {seeded} vote responses for {len(cases)} cases; missing {missing}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
