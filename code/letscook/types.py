"""Typed one-way flow: Clauses -> Contract -> Facts -> Allocation -> Claims -> Row."""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

import jsonschema

SCHEMA_DIR = Path(__file__).parent / "schemas"
OUTPUT_COLUMNS = [
    "case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
    "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale",
]
JSON_COLUMNS = [c for c in OUTPUT_COLUMNS if c.endswith("_json")]
STATUSES = ("confirmed", "pending", "unavailable", "partial_window", "projected")


# Typed handoffs. The Contract (parse.py) and Findings (investigate.py) cross a stage boundary as dicts; check_handoff states and
# enforces their shape where they cross (agent._solve), so a stage that drops a key fails loudly instead of deciding on a default.
CONTRACT_KEYS = ("parse_status", "unresolved_clauses", "objective", "allocation", "options", "exclusions", "max_uses_per_option",
                 "constraints", "financial_terms", "test", "asks", "limit_terms")
FINDINGS_KEYS = ("findings", "dropped", "steps", "cap_hit", "code_opened_share")
_HANDOFF_TYPES = {
    "contract": {"parse_status": str, "unresolved_clauses": list, "objective": str, "allocation": dict, "constraints": list,
                 "financial_terms": dict, "limit_terms": dict},
    "findings": {"findings": list, "dropped": (list, int), "steps": int, "cap_hit": bool},
}


class Contract(dict):
    """The parsed request (see CONTRACT_KEYS). A dict subtype so it stays JSON-serialisable in traces."""


class Findings(dict):
    """The investigation result (see FINDINGS_KEYS). Advisory: never moves an allocation (EX-4)."""


def check_handoff(kind: str, obj: dict) -> None:
    """Raise TypeError naming the first missing or mistyped key of a stage handoff."""
    for key, typ in _HANDOFF_TYPES[kind].items():
        if key not in obj:
            raise TypeError(f"{kind} handoff is missing {key}")
        if not isinstance(obj[key], typ):
            raise TypeError(f"{kind} handoff has a wrong type for {key}: {type(obj[key]).__name__}")


@dataclass(frozen=True)
class Clause:
    text: str
    kind: str  # definition | context | ask | rule
    span: tuple[int, int] = (0, 0)


@dataclass
class Fact:
    name: str
    value: Any
    unit: str
    status: str
    source_ids: list[str] = field(default_factory=list)
    formula: str = ""


@dataclass
class Claim:
    kind: str
    entity: str
    scope: str | None
    metric: str
    value: Any
    unit: str
    status: str
    source_ids: list[str]
    text: str


@dataclass
class Allocation:
    ad_variant_id: str
    scope_id: str
    allocation_usd: float

    def to_json(self) -> dict:
        return {"ad_variant_id": self.ad_variant_id, "scope": {"scope_id": self.scope_id},
                "allocation_usd": self.allocation_usd}


@dataclass
class Row:
    case_id: str
    allocations: list[dict] = field(default_factory=list)
    unallocated_budget_usd: float = 0
    decision_metrics: list[dict] = field(default_factory=list)
    creative_recommendations: list[dict] = field(default_factory=list)
    comparisons: list[dict] = field(default_factory=list)
    evidence_refs: list[dict] = field(default_factory=list)
    rationale: str = ""
    decision_status: str = "decided"      # decided | unresolved
    execution_status: str = "ok"          # ok | failed (never a business decision)
    cap_notes: list = field(default_factory=list)  # internal: cells bounded only by the budget
    decision_reason: str = ""             # "", no_feasible_allocation:gates | no_feasible_allocation:objective
    claims: list = field(default_factory=list)  # internal ledger, not written to the CSV
    investigation: dict = field(default_factory=dict)  # internal: findings, dropped count, steps, cap flag (trace)
    optimality: dict = field(default_factory=dict)  # internal: run-time optimality certificate result (trace)
    parse: dict = field(default_factory=dict)  # internal: parse_status and both readings per field (trace)
    fit: dict = field(default_factory=dict)  # internal: placement-fit verdict, facets and per-ad checks (trace)
    opened_records: list = field(default_factory=list)  # internal opened-records ledger (tools.py), written to the case trace

    def asdict(self) -> dict:
        return asdict(self)


def load_schema(column: str) -> dict:
    name = "contract" if column == "contract" else column
    return json.loads((SCHEMA_DIR / f"{name}.schema.json").read_text(encoding="utf-8"))


def validate_cell(column: str, cell: str) -> None:
    """Raise jsonschema.ValidationError if a CSV cell breaks its column schema."""
    jsonschema.validate(json.loads(cell), load_schema(column))


def compact(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
