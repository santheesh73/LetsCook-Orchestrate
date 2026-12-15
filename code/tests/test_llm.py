"""S1 (REQ-A17, A18, A21, A22, A24): model-call runtime hardening."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from letscook import flags, llm, wording  # noqa: E402


class Boom(Exception):
    def __init__(self, status: int, code: str = "", msg: str = "x"):
        super().__init__(msg)
        self.status_code, self.code = status, code


def test_retry_classes_and_no_quota_retry():
    for s in (408, 409, 429, 500, 503):
        assert llm.retryable(Boom(s))
    for s in (400, 401, 403, 404, 422):
        assert not llm.retryable(Boom(s))
    assert not llm.retryable(Boom(429, "insufficient_quota"))  # quota is never retried
    assert not llm.retryable(Boom(429, "", "You exceeded your current quota"))
    assert llm.backoff(0) <= llm.backoff(5) <= 8.0  # capped


def test_missing_key_stops_run(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(llm.NoKey):
        llm.require_key()
    monkeypatch.setenv("OPENAI_API_KEY", "proxy-injected")
    llm.require_key()


def test_usage_record_fields(tmp_path, monkeypatch):
    monkeypatch.setattr(llm, "USAGE", tmp_path / "u.jsonl")
    monkeypatch.setattr(llm, "CACHE", tmp_path / "cache")
    calls = []

    class Msg:
        content = '{"reason": "ok"}'

    class Resp:
        choices = [type("C", (), {"message": Msg})]
        usage = type("U", (), {"prompt_tokens": 100, "completion_tokens": 20})

    class Client:
        class chat:  # noqa: N801
            class completions:  # noqa: N801
                @staticmethod
                def create(**kw):
                    calls.append(kw)
                    return Resp

    with llm.context("write", "case_x"):
        out = llm.call_json("s", "u", {"type": "object"}, "gpt-6.1-sol", client=Client)
    assert out == {"reason": "ok"} and len(calls) == 1
    rec = json.loads((tmp_path / "u.jsonl").read_text().splitlines()[0])
    assert {"stage", "case_id", "model", "input_tokens", "output_tokens", "cost_usd", "latency", "cached"} <= set(rec)
    assert rec["stage"] == "write" and rec["case_id"] == "case_x"
    assert abs(rec["cost_usd"] - (100 * 2.0 + 20 * 10.0) / 1e6) < 1e-9
    assert "sk-" not in json.dumps(rec) and "api_key" not in json.dumps(rec).lower()
    with llm.context("write", "case_x"):  # second call is a cache hit: no new model call
        llm.call_json("s", "u", {"type": "object"}, "gpt-6.1-sol", client=Client)
    assert len(calls) == 1
    # --no-cache skips the read but not the write
    llm.set_no_cache(True)
    try:
        with llm.context("write", "case_x"):
            llm.call_json("s", "u", {"type": "object"}, "gpt-6.1-sol", client=Client)
    finally:
        llm.set_no_cache(False)
    assert len(calls) == 2


def test_offline_never_calls_the_model(tmp_path, monkeypatch):
    monkeypatch.setattr(llm, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(llm, "USAGE", tmp_path / "u.jsonl")
    llm.set_offline(True)
    try:
        with pytest.raises(llm.CacheMiss):
            llm.call_json("s", "u", {"type": "object"}, "m", client=object())
    finally:
        llm.set_offline(False)


def test_cost_guard_projects(monkeypatch):
    monkeypatch.setenv("COST_GUARD_USD", "60")
    llm.cost_guard(spent=1.0, done=30, total=500)  # projects about $17
    with pytest.raises(llm.CostGuard):
        llm.cost_guard(spent=4.0, done=30, total=500)  # projects about $67
    llm.cost_guard(spent=0.0, done=0, total=500)  # nothing run yet: no projection


def test_failed_call_flags_row(tmp_path, monkeypatch):
    monkeypatch.setattr(llm, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(llm, "USAGE", tmp_path / "u.jsonl")
    monkeypatch.setenv("OPENAI_API_KEY", "proxy-injected")
    flags.reset()

    class Client:
        class chat:  # noqa: N801
            class completions:  # noqa: N801
                @staticmethod
                def create(**kw):
                    raise Boom(400, "", "bad request")

    monkeypatch.setattr(llm, "_make_client", lambda: Client)
    with llm.context("write", "case_flag"):
        assert wording.refine("Draft with 3 numbers 4 and 5.") == "Draft with 3 numbers 4 and 5."  # fails closed to code text
    rows = flags.rows()
    assert rows and rows[0]["case_id"] == "case_flag" and rows[0]["stage"] == "write"
    out = tmp_path / "flags.csv"
    flags.write(out)
    assert out.read_text().splitlines()[0] == "case_id,stage,reason"


def test_unparseable_output_is_negative_cached(tmp_path, monkeypatch):
    monkeypatch.setattr(llm, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(llm, "USAGE", tmp_path / "u.jsonl")
    calls = []

    class Msg:
        content = ""

    class Resp:
        choices = [type("C", (), {"message": Msg})]
        usage = type("U", (), {"prompt_tokens": 10, "completion_tokens": 5})

    class Client:
        class chat:  # noqa: N801
            class completions:  # noqa: N801
                @staticmethod
                def create(**kw):
                    calls.append(kw)
                    return Resp

    for _ in range(2):
        with pytest.raises(llm.CallFailed):
            llm.call_json("s", "u", {"type": "object"}, "m", client=Client)
    assert len(calls) == 2  # first run: one try plus one parse retry; the second run replays the failure for free


def test_cache_dir_override_keeps_the_main_cache_untouched(monkeypatch, tmp_path):  # REQ-A17 noise runs
    import importlib
    import os
    prev = os.environ.get("LETSCOOK_CACHE_DIR")  # the suite's own fixture dir (conftest): restored afterwards
    monkeypatch.setenv("LETSCOOK_CACHE_DIR", str(tmp_path / "noise"))
    importlib.reload(llm)
    try:
        assert llm.CACHE == tmp_path / "noise"
        monkeypatch.delenv("LETSCOOK_CACHE_DIR")
        importlib.reload(llm)
        default = llm.CACHE
    finally:
        if prev is not None:
            os.environ["LETSCOOK_CACHE_DIR"] = prev
        importlib.reload(llm)
    assert default.name == "cache" and default.parent == Path(llm.__file__).resolve().parents[1]


def test_output_limit_error_becomes_a_retryable_call_failure(tmp_path, monkeypatch):  # REQ-A18 (measured in the R4 noise run)
    monkeypatch.setattr(llm, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(llm, "USAGE", tmp_path / "u.jsonl")
    monkeypatch.setenv("OPENAI_API_KEY", "proxy-injected")

    class Client:
        class chat:  # noqa: N801
            class completions:  # noqa: N801
                @staticmethod
                def create(**kw):
                    raise Boom(400, "", "Could not finish the message because max_tokens or model output limit was reached.")

    monkeypatch.setattr(llm, "_make_client", lambda: Client)
    with pytest.raises(llm.CallFailed):
        llm.call_json("s", "u", {"type": "object"}, "m")
