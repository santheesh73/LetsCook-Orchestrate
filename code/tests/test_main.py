"""S1 (REQ-C8, A20, A23): run harness flags, offline rule, per-case traces and checkpoints."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import main as lc_main  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


def test_refuses_offline_write_to_root_output(tmp_path):
    assert lc_main.main(["--offline", "--limit", "1", "--out", str(ROOT / "output.csv")]) == 2
    assert lc_main.main(["--offline", "--limit", "1", "--out", str(ROOT / "output_sample.csv"), "--sample"]) == 2


def test_flags_and_per_case_trace(tmp_path):
    out = tmp_path / "o.csv"
    tr = tmp_path / "traces"
    rc = lc_main.main(["--sample", "--offline", "--limit", "3", "--out", str(out), "--trace-dir", str(tr),
                       "--flags", str(tmp_path / "flags.csv"), "--unread", str(tmp_path / "unread.csv")])
    assert rc == 0
    assert (tmp_path / "unread.csv").read_text().splitlines()[0] == "file,reason"
    rows = list(csv.DictReader(open(out, encoding="utf-8")))
    assert len(rows) == 3
    for r in rows:
        t = json.loads((tr / "cases" / f"{r['case_id']}.json").read_text(encoding="utf-8"))
        assert t["case_id"] == r["case_id"] and t["fingerprint"] and "row" in t
    assert (tmp_path / "flags.csv").read_text().splitlines()[0] == "case_id,stage,reason"
    # resume: a second run reuses the checkpoints and writes identical bytes
    out2 = tmp_path / "o2.csv"
    assert lc_main.main(["--sample", "--offline", "--limit", "3", "--out", str(out2), "--trace-dir", str(tr),
                         "--flags", str(tmp_path / "f2.csv")]) == 0
    assert out.read_bytes() == out2.read_bytes()


def test_shuffle_workers_and_cases_keep_input_order(tmp_path):
    a, b = tmp_path / "a.csv", tmp_path / "b.csv"
    base = ["--sample", "--offline", "--limit", "4", "--trace-dir", str(tmp_path / "t"), "--flags", str(tmp_path / "f.csv")]
    assert lc_main.main(base + ["--out", str(a)]) == 0
    assert lc_main.main(base + ["--out", str(b), "--shuffle", "--workers", "2", "--no-cache"]) == 0
    assert a.read_bytes() == b.read_bytes()
    ids = [r["case_id"] for r in csv.DictReader(open(a, encoding="utf-8"))]
    c = tmp_path / "c.csv"
    assert lc_main.main(["--sample", "--offline", "--cases", ids[2], "--out", str(c), "--trace-dir", str(tmp_path / "t2"),
                         "--flags", str(tmp_path / "f3.csv")]) == 0
    assert [r["case_id"] for r in csv.DictReader(open(c, encoding="utf-8"))] == [ids[2]]


def test_missing_key_stops_run_before_row_1(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    out = tmp_path / "o.csv"
    assert lc_main.main(["--sample", "--limit", "1", "--out", str(out), "--trace-dir", str(tmp_path / "t")]) == 2
    assert not out.exists()


def test_flags_survive_a_resumed_run(tmp_path):  # a case replayed from its checkpoint keeps the flags it raised when it was computed
    from letscook import flags
    from letscook.types import Row

    class Fake:
        def solve(self, case):
            flags.add(case["case_id"], "investigate", "loop cap of 8 steps reached without finishing")
            return Row(case["case_id"], unallocated_budget_usd=5)

    case = {"case_id": "case_flagged"}
    lc_main._LOCAL.agent = Fake()
    try:
        flags.reset()
        lc_main.solve_case(case, tmp_path, "fp1", True)  # computed: raises the flag and writes the checkpoint
        assert [r["case_id"] for r in flags.rows()] == ["case_flagged"]
        flags.reset()
        lc_main.solve_case(case, tmp_path, "fp1", True)  # resumed from the checkpoint
        assert [(r["case_id"], r["stage"]) for r in flags.rows()] == [("case_flagged", "investigate")]
    finally:
        del lc_main._LOCAL.agent
