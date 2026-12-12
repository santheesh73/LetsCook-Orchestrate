"""Constraint Compiler: OpenAI Structured Outputs on residual clauses only (cached). Falls back to scanner."""
from __future__ import annotations

import os

from . import llm
from .scanner import scan

SYSTEM = ("You convert ONE marketing-request clause into typed constraints. Quote the full clause as `span`. "
          "Never invent numbers. If unsure, return the clause in unresolved with severity hard or optional.")
SCHEMA = {
    "type": "object", "additionalProperties": False, "required": ["constraints", "unresolved"],
    "properties": {
        "constraints": {"type": "array", "items": {
            "type": "object", "additionalProperties": False,
            "required": ["type", "operator", "value", "scope", "span"],
            "properties": {"type": {"type": "string"}, "operator": {"type": "string"}, "value": {"type": "number"},
                           "scope": {"enum": ["candidate", "market", "portfolio"]}, "span": {"type": "string"}}}},
        "unresolved": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["span", "severity"],
            "properties": {"span": {"type": "string"}, "severity": {"enum": ["hard", "optional"]}}}}}}


def compile_contract(case: dict, residual_clauses: list[str], client=None) -> dict:
    """Start from the scanner contract; add compiler output only for residual clauses.
    Every returned span must be a substring of the question, else the constraint is dropped."""
    contract = scan(case)
    model = os.environ.get("OPENAI_MODEL_TEXT", "")
    if not residual_clauses or not (model and (client or os.environ.get("OPENAI_API_KEY"))):
        return contract
    version = os.environ.get("PROMPT_VERSION", "v1") + "/" + os.environ.get("SCHEMA_VERSION", "v1")
    for clause in residual_clauses:
        out = llm.call_json(SYSTEM, f"campaign={case['campaign_id']}\nclause: {clause}", SCHEMA, model,
                            client=client, version=version)
        for c in out["constraints"]:
            if c["span"] in case["question"]:
                contract["constraints"].append({**c, "applies_when": None, "source_type": "compiler"})
        for u in out["unresolved"]:
            if u["span"] in case["question"]:
                contract["unresolved_clauses"].append(u)
        contract["parse_status"] = "partial" if contract["unresolved_clauses"] else "complete"
    return contract
