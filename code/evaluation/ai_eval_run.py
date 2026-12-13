"""AI eval of a finished output: four decomposed judge checks (gpt-6.2-sol) on every row, with the detail behind each finding,
plus pairwise usefulness against the worked plans on the samples. Scoring only: it never edits output.

usage: python3 code/evaluation/ai_eval_run.py samples|scored|both
writes code/evaluation/ai_eval_full.json and code/evaluation/ai_eval_full.md
"""
from __future__ import annotations

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import judge  # noqa: E402
from judge import ROOT, ledger, rows, stated  # noqa: E402

EV = ROOT / "code" / "evaluation"


def numbers_detail(row: dict, req: dict) -> list:
    """Same prompt as judge.number_check (so it replays from the same cache entry), returning the violations themselves."""
    r = judge.j("You audit number binding. The LEDGER lists each ad with its place and values. List only numbers in the TEXT that CONTRADICT the "
                "ledger: the same ad and place shown with a different value, or a value that the ledger gives to a different ad or place. Ignore "
                "numbers the ledger does not cover (dates, counts, totals, rates per $100) and anything you cannot check. Empty list if none.",
                "LEDGER:\n" + "\n".join(ledger(row)) + stated(req) + "\n\nTEXT: " + row["rationale"], judge.VIOL)
    return r["violations"]


def one(req: dict, row: dict) -> dict:
    asks = judge.ask_detail(req, row)
    nums = numbers_detail(row, req)
    st, ca = judge.status_check(row), judge.causal_check(row)
    missed = [a for a in asks if not a["answered"]]
    fails = {k: v for k, v in {"ask_coverage": missed, "number_binding": nums, "status_honesty": st, "causal_overreach": ca}.items() if v}
    return {"verdict": "FAIL" if fails else "PASS", "asks": len(asks), "fails": fails}


def run(req_path: Path, out_path: Path) -> dict:
    req, out = rows(req_path), rows(out_path)
    ids = sorted(out, key=lambda c: int(c.split("_")[1]))
    with ThreadPoolExecutor(max_workers=8) as ex:
        return dict(zip(ids, ex.map(lambda c: one(req[c], out[c]), ids), strict=True))


def summary(res: dict) -> dict:
    s = {"rows": len(res), "pass": sum(r["verdict"] == "PASS" for r in res.values())}
    s["fail"] = s["rows"] - s["pass"]
    for c in judge.CHECKS:
        s[c] = sum(1 for r in res.values() if c in r["fails"])
    return s


def md(name: str, res: dict) -> list[str]:
    s = summary(res)
    lines = [f"## {name}: {s['pass']} PASS / {s['fail']} FAIL of {s['rows']} rows", "",
             "| check | rows flagged |", "|---|---|", *[f"| {c} | {s[c]} |" for c in judge.CHECKS], "", "Flagged rows:", ""]
    for cid, r in res.items():
        for c, v in r["fails"].items():
            if c == "ask_coverage":
                d = "; ".join(f"[{a['family']}] {a['ask'][:140]}" for a in v)
            elif c == "number_binding":
                d = "; ".join(json.dumps(x, ensure_ascii=False)[:160] for x in v)
            else:
                d = "flag raised"
            lines.append(f"- {cid} · {c}: {d}")
    return lines + [""]


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "both"
    data: dict = {}
    if mode in ("samples", "both"):
        data["samples"] = run(ROOT / "dataset" / "sample_marketing_requests.csv", ROOT / "output_sample.csv")
        sreq = rows(ROOT / "dataset" / "sample_marketing_requests.csv")
        data["pairwise"] = judge.pairwise(rows(ROOT / "output_sample.csv"), rows(ROOT / "dataset" / "sample_output.csv"), sreq)
    if mode in ("scored", "both"):
        data["scored"] = run(ROOT / "dataset" / "marketing_requests.csv", ROOT / "output.csv")
    (EV / "ai_eval_full.json").write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    text = ["# AI eval, full run (judge model gpt-6.2-sol; raw verdicts before human adjudication)", ""]
    for k in ("samples", "scored"):
        if k in data:
            text += md(k, data[k])
    if "pairwise" in data:
        p = data["pairwise"]
        text += [f"## Pairwise vs worked plans (37 samples): ours {p['ours']}, worked {p['worked']}, tie {p['tie']}", ""]
    (EV / "ai_eval_full.md").write_text("\n".join(text), encoding="utf-8")
    print({k: summary(v) for k, v in data.items() if k != "pairwise"}, data.get("pairwise", {}).get("ours"), "spent", round(judge.llm.spent_usd(), 2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
