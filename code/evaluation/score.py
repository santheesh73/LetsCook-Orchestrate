"""Per-column scorer for the 37 worked plans: python3 -I code/evaluation/score.py [--ours P] [--save F] [--vs F].
Thin wrapper over sample_accuracy.part1 (exact-field matches, no model). --vs prints the delta against a saved baseline."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sample_accuracy as sa  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ours", type=Path, default=sa.ROOT / "output_sample.csv")
    ap.add_argument("--gold", type=Path, default=sa.ROOT / "dataset" / "sample_output.csv")
    ap.add_argument("--save", type=Path)
    ap.add_argument("--vs", type=Path)
    a = ap.parse_args()
    tot, _ = sa.part1(sa.rows(a.gold), sa.rows(a.ours))
    base = json.loads(a.vs.read_text()) if a.vs else {}
    worse = 0
    print(f"{'column':<58}{'ours':>10}{'total':>8}{'delta':>8}")
    for k, (m, n) in tot.items():
        d = m - base.get(k, [m, n])[0] if base else 0
        worse += d < 0
        print(f"{k:<58}{m:>10}{n:>8}{d:>+8}" if base else f"{k:<58}{m:>10}{n:>8}")
    if a.save:
        a.save.parent.mkdir(parents=True, exist_ok=True)
        a.save.write_text(json.dumps(tot, indent=1, sort_keys=True), encoding="utf-8")
    if base:
        print(f"columns worse than baseline: {worse}")
    return 1 if worse else 0


if __name__ == "__main__":
    raise SystemExit(main())
