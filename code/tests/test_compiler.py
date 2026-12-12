import json
import os
from types import SimpleNamespace

from proofplan import llm
from proofplan.compiler import compile_contract


class FakeClient:
    def __init__(self, payload):
        self.calls = 0
        self.payload = payload
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

    def _create(self, **kw):
        self.calls += 1
        msg = SimpleNamespace(content=json.dumps(self.payload))
        return SimpleNamespace(choices=[SimpleNamespace(message=msg)],
                               usage=SimpleNamespace(prompt_tokens=10, completion_tokens=5))


CASE = {"case_id": "x", "campaign_id": "c", "question": "Keep spend per market under 40 dollars.",
        "objective": "cost_per_outcome"}


def test_no_key_returns_scanner_contract(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_MODEL_TEXT", raising=False)
    assert compile_contract(CASE, ["Keep spend per market under 40 dollars."])["parse_status"] == "fallback"


def test_spans_must_be_substrings_and_results_cached(monkeypatch, tmp_path):
    monkeypatch.setattr(llm, "CACHE", tmp_path)
    monkeypatch.setattr(llm, "USAGE", tmp_path / "u.jsonl")
    monkeypatch.setenv("OPENAI_MODEL_TEXT", "fake-model")
    good = {"type": "market_cap", "operator": "<=", "value": 40, "scope": "market",
            "span": "Keep spend per market under 40 dollars."}
    bad = dict(good, span="invented clause")
    client = FakeClient({"constraints": [good, bad], "unresolved": []})
    c1 = compile_contract(CASE, [good["span"]], client=client)
    assert [x["span"] for x in c1["constraints"]] == [good["span"]] and c1["parse_status"] == "complete"
    compile_contract(CASE, [good["span"]], client=client)
    assert client.calls == 1  # second call served from the content-addressed cache
    assert os.path.getsize(tmp_path / "u.jsonl") > 0
