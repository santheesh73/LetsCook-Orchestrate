"""REQ-A25: typed one-way handoffs Contract -> EvidenceView -> Findings -> Allocation + Facts -> Row, checked where they cross."""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from letscook import types as T  # noqa: E402
from letscook.agent import Agent  # noqa: E402
from letscook.db import DATASET  # noqa: E402


def _case(n: int = 0) -> dict:
    return list(csv.DictReader(open(DATASET / "sample_marketing_requests.csv", encoding="utf-8")))[n]


def test_handoff_types_exist_and_name_their_keys():
    for name in ("Contract", "Findings"):
        assert hasattr(T, name), name
    assert {"parse_status", "unresolved_clauses", "allocation", "constraints", "limit_terms"} <= set(T.CONTRACT_KEYS)
    assert {"findings", "dropped", "steps", "cap_hit"} <= set(T.FINDINGS_KEYS)


def test_check_handoff_rejects_a_contract_missing_a_key():
    good = {k: None for k in T.CONTRACT_KEYS}
    good.update(parse_status="agreed", unresolved_clauses=[], constraints=[], allocation={}, limit_terms={}, objective="x", financial_terms={})
    T.check_handoff("contract", good)
    bad = dict(good)
    del bad["unresolved_clauses"]
    with pytest.raises(TypeError, match="unresolved_clauses"):
        T.check_handoff("contract", bad)
    with pytest.raises(TypeError, match="parse_status"):
        T.check_handoff("contract", dict(good, parse_status=3))


def test_real_contract_and_findings_pass_the_check_in_a_run():
    agent = Agent()
    row = agent.solve(_case(2))
    assert row.execution_status == "ok"
    assert row.parse.get("status") in {"agreed", "resolved", "unresolved", "model_only", "fallback"}
