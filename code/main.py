"""python3 code/main.py [--sample] -> output.csv at the repo root (per-case traces and checkpoints in code/traces/cases/).

Flags: --input CSV, --cases id,id, --limit N, --no-cache (fresh model calls and no checkpoints), --shuffle (process order only),
--workers N, --offline (tests only: replays the cache, writes to scratch/, never touches root output.csv)."""
from __future__ import annotations

import argparse
import csv
import json
import os
import random
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from dataclasses import fields
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from letscook import flags, llm, media  # noqa: E402
from letscook.agent import Agent  # noqa: E402
from letscook.fingerprint import run_fingerprint  # noqa: E402
from letscook.types import Row  # noqa: E402
from letscook.writer import RunInvalid, write_csv  # noqa: E402

CODE = Path(__file__).resolve().parent
ROOT = next((b for b in (Path(os.environ["DATASET_ROOT"]) if os.environ.get("DATASET_ROOT") else CODE.parent, CODE.parent, CODE, Path.cwd())
             if (b / "dataset" / "marketing_requests.csv").exists()), CODE.parent)
SHUFFLE_SEED = 0  # chosen: fixed so a shuffled run is itself reproducible
_LOCAL = threading.local()


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", action="store_true", help="run the 37 worked requests")
    ap.add_argument("--input", type=Path, default=None)
    ap.add_argument("--cases", default="", help="comma-separated case ids")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--no-cache", action="store_true")
    ap.add_argument("--shuffle", action="store_true")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--trace-dir", type=Path, default=CODE / "traces")
    ap.add_argument("--flags", type=Path, default=CODE / "evaluation" / "flags.csv")
    ap.add_argument("--unread", type=Path, default=CODE / "evaluation" / "unread.csv")
    return ap.parse_args(argv)


def load_cases(args: argparse.Namespace) -> list[dict]:
    src = args.input or ROOT / "dataset" / ("sample_marketing_requests.csv" if args.sample else "marketing_requests.csv")
    with open(src, encoding="utf-8", newline="") as f:
        cases = list(csv.DictReader(f))
    if args.cases:
        want = [c.strip() for c in args.cases.split(",") if c.strip()]
        cases = [c for c in cases if c["case_id"] in want]
    return cases[:args.limit] if args.limit else cases


def out_path(args: argparse.Namespace) -> Path:
    name = "output_sample.csv" if args.sample else "output.csv"
    if args.out:
        return args.out
    return ROOT / "scratch" / name if args.offline else ROOT / name


def is_root_output(p: Path) -> bool:
    return p.resolve() in {(ROOT / "output.csv").resolve(), (ROOT / "output_sample.csv").resolve()}


def solve_case(case: dict, trace_dir: Path, fingerprint: str, use_checkpoint: bool) -> Row:
    cp = trace_dir / "cases" / f"{case['case_id']}.json"
    if use_checkpoint and cp.exists():
        t = json.loads(cp.read_text(encoding="utf-8"))
        if t.get("fingerprint") == fingerprint:
            for fl in t.get("flags", []):  # the flags this case raised when it was computed: a resumed run must keep them
                flags.add(fl["case_id"], fl["stage"], fl["reason"])
            return Row(**{k: v for k, v in t["row"].items() if k in {f.name for f in fields(Row)}})
    if not hasattr(_LOCAL, "agent"):
        _LOCAL.agent = Agent()
    with llm.context("write", case["case_id"]):
        row = _LOCAL.agent.solve(case)
    cp.parent.mkdir(parents=True, exist_ok=True)
    tmp = cp.with_suffix(".tmp")
    tmp.write_text(json.dumps({"case_id": row.case_id, "fingerprint": fingerprint, "row": row.asdict(),
                               "flags": [f for f in flags.rows() if f["case_id"] == row.case_id]}, ensure_ascii=False), encoding="utf-8")
    tmp.replace(cp)
    return row


def run_cases(cases: list[dict], args: argparse.Namespace) -> list[Row]:
    fp = run_fingerprint()
    order = list(range(len(cases)))
    if args.shuffle:
        random.Random(SHUFFLE_SEED).shuffle(order)
    done: dict[int, Row] = {}
    start, lock = llm.spent_usd(), threading.Lock()

    def work(i: int) -> None:
        row = solve_case(cases[i], args.trace_dir, fp, not args.no_cache)
        with lock:
            done[i] = row
            llm.cost_guard(llm.spent_usd() - start, len(done), len(cases))

    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        for fut in [ex.submit(work, i) for i in order]:
            fut.result()
    return [done[i] for i in range(len(cases))]


def write_traces(rows: list[Row], args: argparse.Namespace) -> None:
    args.trace_dir.mkdir(parents=True, exist_ok=True)
    with open(args.trace_dir / ("sample.jsonl" if args.sample else "scored.jsonl"), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps({"case_id": r.case_id, "decision_status": r.decision_status,
                                "execution_status": r.execution_status,
                                "decision_reason": r.decision_reason,
                                "cap_notes": r.cap_notes,
                                "allocations": r.allocations,
                                "unallocated": r.unallocated_budget_usd, "parse": r.parse,
                                "investigation": r.investigation, "optimality": r.optimality, "fit": r.fit, "opened_records": r.opened_records}, ensure_ascii=False) + "\n")


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    out = out_path(args)
    if args.offline and is_root_output(out):
        print("refused: --offline never writes the root output.csv (use scratch/)", file=sys.stderr)
        return 2
    if not args.offline:
        try:
            llm.require_key()
        except llm.NoKey:
            print("OPENAI_API_KEY is not set: the run stops before row 1 (use --offline only for tests)", file=sys.stderr)
            return 2
    llm.set_offline(args.offline)
    llm.set_no_cache(args.no_cache)
    flags.reset()
    media.reset_unread()
    cases = load_cases(args)
    try:
        rows = run_cases(cases, args)
    except llm.CostGuard as exc:
        print(f"stopped by cost guard: {exc}", file=sys.stderr)
        return 3
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        write_csv(rows, out, cases)
    except RunInvalid as exc:
        print(f"refused to write {out}: {exc}", file=sys.stderr)
        return 4
    write_traces(rows, args)
    flags.write(args.flags)
    media.write_unread(args.unread)
    failed = sum(r.execution_status == "failed" for r in rows)
    print(f"wrote {out} rows={len(rows)} failed={failed} flags={len(flags.rows())} unread={len(media.unread_rows())}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
