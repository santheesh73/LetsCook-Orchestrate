"""Ask coverage on every scored row: the scanner extracts the asks, the judge answers yes/no + quote per ask.
Usage: python3 -I code/evaluation/ask_coverage_all.py [--out code/evaluation/ask_coverage_all.md] [--json /tmp/x.json]"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import judge as J  # noqa: E402

ROOT = J.ROOT


def run(req_path: Path, out_path: Path) -> list[dict]:
    req, out = J.rows(req_path), J.rows(out_path)
    ids = sorted(out)
    with ThreadPoolExecutor(max_workers=8) as ex:
        det = list(ex.map(lambda c: J.ask_detail(req[c], out[c]), ids))
    return [{"case_id": c, **d} for c, ds in zip(ids, det, strict=True) for d in ds]


def report(rows: list[dict], title: str) -> str:
    fam = defaultdict(lambda: [0, 0])
    for r in rows:
        fam[r["family"]][0] += 1
        fam[r["family"]][1] += int(not r["answered"])
    lines = [f"# {title}", "", "| family | asks | judged missed | miss rate |", "|---|---|---|---|"]
    for k, (n, m) in sorted(fam.items(), key=lambda kv: -kv[1][1]):
        lines.append(f"| {k} | {n} | {m} | {m / n * 100:.1f}% |")
    tn, tm = sum(v[0] for v in fam.values()), sum(v[1] for v in fam.values())
    lines += [f"| **all** | {tn} | {tm} | {tm / tn * 100:.1f}% |", "", "## Missed asks", "", "| case_id | family | ask | judge quote |", "|---|---|---|---|"]
    lines += [f"| {r['case_id']} | {r['family']} | {r['ask'][:80]} | {r['quote'][:100].replace('|', '/')} |" for r in rows if not r["answered"]]
    return "\n".join(lines) + "\n"


def main() -> int:
    rows = run(ROOT / "dataset" / "marketing_requests.csv", ROOT / "output.csv")
    if "--json" in sys.argv:
        Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(rows), encoding="utf-8")
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else ROOT / "code" / "evaluation" / "ask_coverage_all.md"
    out.write_text(report(rows, "Ask coverage on all 500 scored rows (judge yes/no per scanner ask)"), encoding="utf-8")
    print(report(rows, "ask coverage")[:1800])
    print(f"spent ${J.llm.spent_usd():.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
