"""Single adapter for all model calls: temp 0, JSON-schema responses, content-addressed cache, retries, usage log."""
from __future__ import annotations

import hashlib
import json
import os
import time
from pathlib import Path

CACHE = Path(__file__).resolve().parents[1] / "cache"
USAGE = Path(__file__).resolve().parents[1] / "traces" / "llm_usage.jsonl"


class NoKey(RuntimeError):
    """Raised when no OPENAI_API_KEY is configured; callers fall back to the regex scanner."""


def cache_key(*parts: str) -> str:
    return hashlib.sha256("\x1f".join(parts).encode()).hexdigest()


def call_json(system: str, user: str, schema: dict, model: str, *, client=None, version: str = "v1") -> dict:
    """Return parsed JSON. Cached by sha256(system,user,schema,model,version)."""
    key = cache_key(system, user, json.dumps(schema, sort_keys=True), model, version)
    path = CACHE / f"{key}.json"
    if path.exists():
        _log(model, 0, 0, True, 0, 0.0)
        return json.loads(path.read_text(encoding="utf-8"))
    if client is None:
        if not os.environ.get("OPENAI_API_KEY"):
            raise NoKey("OPENAI_API_KEY not set")
        from openai import OpenAI
        client = OpenAI()
    retries = int(os.environ.get("MAX_RETRIES", "2"))
    parse_retry = True
    for attempt in range(retries + 1):
        t0 = time.time()
        try:
            resp = client.chat.completions.create(
                model=model, temperature=0,
                messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
                response_format={"type": "json_schema",
                                 "json_schema": {"name": "out", "schema": schema, "strict": True}})
            text = resp.choices[0].message.content
            try:
                out = json.loads(text)
            except ValueError:
                if parse_retry:
                    parse_retry = False
                    continue
                raise
            u = resp.usage
            _log(model, u.prompt_tokens, u.completion_tokens, False, attempt, time.time() - t0)
            CACHE.mkdir(exist_ok=True)
            path.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
            return out
        except NoKey:
            raise
        except Exception:
            if attempt == retries:
                raise
            time.sleep(2 ** attempt)
    raise RuntimeError("unreachable")


def _log(model, tin, tout, cached, retries, latency) -> None:
    USAGE.parent.mkdir(exist_ok=True)
    with open(USAGE, "a", encoding="utf-8") as f:
        f.write(json.dumps({"model": model, "input_tokens": tin, "output_tokens": tout, "cached": cached,
                            "retries": retries, "latency": round(latency, 3)}) + "\n")
