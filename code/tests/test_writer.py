"""S8 (REQ-A16): the run-time validator refuses to write a bad run."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from letscook import writer  # noqa: E402
from letscook.types import Row  # noqa: E402

CASES = [{"case_id": "case_a", "budget_usd": "100"}, {"case_id": "case_b", "budget_usd": "50"}]


def _row(cid="case_a", alloc=60, unalloc=40, **kw) -> Row:
    r = Row(cid, allocations=[{"ad_variant_id": "ad_01", "scope": {"scope_id": "scope_1"}, "allocation_usd": alloc}],
            unallocated_budget_usd=unalloc, rationale="Fund ad_01 for $60.")
    for k, v in kw.items():
        setattr(r, k, v)
    return r


def _good():
    return [_row(), _row("case_b", 50, 0)]


def test_good_run_has_no_problems():
    assert writer.validate_run(_good(), CASES) == []


def test_validator_refuses_bad_row(tmp_path):  # REQ-A16
    bad = [_row(), _row("case_b", 40, 0)]  # 40 + 0 != 50: budget identity broken
    assert any("budget" in p for p in writer.validate_run(bad, CASES))
    out = tmp_path / "output.csv"
    with pytest.raises(writer.RunInvalid):
        writer.write_csv(bad, out, CASES)
    assert not out.exists()  # nothing is written


@pytest.mark.parametrize("rows,needle", [
    ([_row()], "row count"),
    ([_row(), _row("case_a")], "coverage"),
    ([_row(), _row("case_b", 50, 0, rationale="")], "rationale"),
    ([_row(), _row("case_b", 50, 0, decision_status="maybe")], "decision_status"),
    ([_row(), _row("case_b", 50, 0, execution_status="weird")], "execution_status"),
    ([_row(), _row("case_b", 50, 0, decision_metrics=[{"primary": {"status": "approx"}}])], "status"),
])
def test_validator_problems(rows, needle):
    assert any(needle in p for p in writer.validate_run(rows, CASES))


def test_written_file_is_checked(tmp_path):
    out = tmp_path / "output.csv"
    writer.write_csv(_good(), out, CASES)
    assert writer.check_file(out, 2) == []
    out.write_bytes(out.read_bytes().replace(b"\n", b"\r\n"))
    assert any("LF" in p for p in writer.check_file(out, 2))
