"""Constrained LLM wording for creative-recommendation reasons. The model only rephrases a code-built draft.
Binding checks: no number that is not in the draft, every quoted/ID token kept, no status upgrade, no causal words.
Any failure (or no key and no cache entry) keeps the code template."""
from __future__ import annotations

import os
import re

from . import flags, llm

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
    except Exception as exc:  # noqa: BLE001 - a failed call fails closed to the code template and flags the row
        flags.add(llm.current()[1], llm.current()[0] or "write", f"{type(exc).__name__}: {exc}")
        return draft
    return out if valid(draft, out) else draft


RATIONALE_SYSTEM = (
    "You rewrite a marketing allocation rationale for a client in the style of a sharp analyst note: the answer first, then "
    "the one or two facts that justify it. Use at most three short sentences and about 300 characters. Plain words, no "
    "jargon like 'scope'. For funded placements keep the ad ID, the place, the dollar amount and the cost or value figure; "
    "also keep the spend and confirmed-outcome counts that back the figure; you may drop the limit wording. Keep the ad that fails the limit with its "
    "percentage and the limit, and keep any pending ad with what clearing would change. Keep the unallocated amount if "
    "stated. Copy every number exactly as written. Add no number, fact or reason that is not in the draft. Do not claim a "
    "cause. Do not call pending evidence confirmed or settled. Output JSON.")
MONEY = re.compile(r"\$\d[\d,]*(?:\.\d+)?")


def _norm(nums) -> set[str]:
    return {f"{float(x.replace(',', '')):g}" for x in nums}


def valid_rationale(draft: str, out: str, must_numbers, must_tokens) -> bool:
    if not out or "\n" in out or len(out) > min(460, len(draft)):
        return False
    if _norm(NUM.findall(out)) - _norm(NUM.findall(draft)):  # no new numbers
        return False
    if any(f"{float(n):g}" not in _norm(NUM.findall(out)) for n in must_numbers):  # key facts kept
        return False
    if any(t not in out for t in must_tokens):
        return False
    if any(t not in out for t in KEEP.findall(draft) if t.startswith(("“", '"'))):
        return False
    if CAUSAL.search(out) and not CAUSAL.search(draft):
        return False
    return not (STATUS.search(out) and not STATUS.search(draft))


def refine_rationale(draft: str, must_numbers=(), must_tokens=()) -> str:
    try:
        out = llm.call_json(RATIONALE_SYSTEM, f"Draft: {draft}", SCHEMA, MODEL, version="rat-v3", max_out=300)["reason"].strip()
    except Exception as exc:  # noqa: BLE001 - a failed call fails closed to the code-rendered text and flags the row
        flags.add(llm.current()[1], llm.current()[0] or "write", f"{type(exc).__name__}: {exc}")
        return draft
    return out if valid_rationale(draft, out, must_numbers, must_tokens) else draft
