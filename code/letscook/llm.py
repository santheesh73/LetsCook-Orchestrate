"""Single adapter for all model calls: default temperature (the sol models reject 0; replay is exact via the cache), JSON-schema responses, content-addressed cache, retries, usage log."""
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


class BudgetExceeded(RuntimeError):
    """Raised before a call that could push total spend past LLM_BUDGET_USD (default $30 of the $100 project credit)."""


# Standard rates confirmed by the user for gpt-6.1-sol and gpt-6.2-sol: $2.00 / $10.00 per 1M tokens (override with env).
def prices() -> tuple[float, float]:
    return float(os.environ.get("PRICE_IN_PER_M") or 2.0), float(os.environ.get("PRICE_OUT_PER_M") or 10.0)


def spent_usd() -> float:
    if not USAGE.exists():
        return 0.0
    pin, pout = prices()
    tot = 0.0
    for line in USAGE.read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        tot += r["input_tokens"] * pin / 1e6 + r["output_tokens"] * pout / 1e6
    return tot


def check_budget(est_in: int = 3000, est_out: int = 1500) -> None:
    pin, pout = prices()
    cap = float(os.environ.get("LLM_BUDGET_USD") or 30.0)
    if spent_usd() + est_in * pin / 1e6 + est_out * pout / 1e6 > cap:
        raise BudgetExceeded(f"LLM budget ${cap:.2f} would be exceeded (spent ${spent_usd():.4f})")


def cache_key(*parts: str) -> str:
    return hashlib.sha256("\x1f".join(parts).encode()).hexdigest()


def call_json(system: str, user, schema: dict, model: str, *, client=None, version: str = "v1", cache_extra: str = "",
              max_out: int = 1500) -> dict:
    """Return parsed JSON. Cached by sha256(system,user,schema,model,version)."""
    key = cache_key(system, user if isinstance(user, str) else json.dumps(user, sort_keys=True), json.dumps(schema, sort_keys=True), model, version, cache_extra)
    path = CACHE / f"{key}.json"
    if path.exists():
        _log(model, 0, 0, True, 0, 0.0)
        return json.loads(path.read_text(encoding="utf-8"))
    if client is None:
        if not os.environ.get("OPENAI_API_KEY"):
            raise NoKey("OPENAI_API_KEY not set")
        from openai import OpenAI
        client = OpenAI()
    check_budget(est_out=max_out)
    retries = int(os.environ.get("MAX_RETRIES", "2"))
    parse_retry = True
    for attempt in range(retries + 1):
        t0 = time.time()
        try:
            resp = client.chat.completions.create(
                model=model, max_completion_tokens=max_out,  # these models accept only the default temperature; determinism comes from the cache
                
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
