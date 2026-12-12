"""Constrained LLM wording for creative-recommendation reasons. The model only rephrases a code-built draft.
Binding checks: no number that is not in the draft, every quoted/ID token kept, no status upgrade, no causal words.
Any failure (or no key and no cache entry) keeps the code template."""
from __future__ import annotations

import os
import re

from . import llm

MODEL = os.environ.get("OPENAI_MODEL_TEXT", "gpt-6.1-sol")
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["reason"], "properties": {"reason": {"type": "string"}}}
SYSTEM = ("You rewrite one client-facing sentence pair about an ad creative. Keep every number, ID, timestamp and quoted "
          "phrase exactly as given and add none. Do not claim a cause; say 'drew', 'shows' or 'is a candidate to test'. "
          "Do not say anything is confirmed or proven unless the draft does. Use at most two sentences.")
NUM = re.compile(r"\d+(?:[.,:]\d+)*")
CAUSAL = re.compile(r"\b(because|caused?|causing|drove|driven|due to|led to|leads to|proves?|proven|guarantee\w*|therefore)\b", re.I)
KEEP = re.compile(r"(?:ad|scope|video-segment|delivery)_\d+|[“\"][^”\"]+[”\"]")
STATUS = re.compile(r"\b(confirmed|settled|validated)\b", re.I)


def valid(draft: str, out: str) -> bool:
    if not out or len(out) > 600 or "\n" in out:
        return False
    if set(NUM.findall(out)) - set(NUM.findall(draft)):
        return False
    if any(t not in out for t in KEEP.findall(draft)):
        return False
    if CAUSAL.search(out) and not CAUSAL.search(draft):
        return False
    return not (STATUS.search(out) and not STATUS.search(draft))


def refine(draft: str) -> str:
    try:
        out = llm.call_json(SYSTEM, f"Draft: {draft}", SCHEMA, MODEL, version=os.environ.get("PROMPT_VERSION", "v1"), max_out=300)["reason"].strip()
    except Exception:  # noqa: BLE001 - any model/key/budget failure keeps the deterministic template
        return draft
    return out if valid(draft, out) else draft
