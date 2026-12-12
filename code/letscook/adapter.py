"""Canonicalization Adapter: normalise -> segment -> classify -> match template registry -> route."""
from __future__ import annotations

import difflib
import json
import re
from functools import lru_cache
from pathlib import Path

from .types import Clause

TEMPLATES_PATH = Path(__file__).parent / "templates.json"
SENT_SPLIT = re.compile(r"(?<=[.?!])\s+(?=[A-Z$\"“(])")
MONEY = re.compile(r"\$\d[\d,]*(?:\.\d+)?")
PCT = re.compile(r"\d+(?:\.\d+)?\s?%")
DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b|\b(?:January|February|March|April|May|June|July|August|September|October|"
                  r"November|December)\s+\d{1,2}(?:,\s*\d{4})?\b")
NUM = re.compile(r"\b\d+(?:\.\d+)?\b")
IDS = [(re.compile(r"\bad_\d+\b"), "<AD>"), (re.compile(r"\bscope_\d+\b"), "<SCOPE>"),
       (re.compile(r"\bdelivery_\d+\b"), "<DELIVERY>"), (re.compile(r"\bab-test_\d+\b"), "<AB_TEST>")]

FAMILIES = [  # (family, regex) in priority order
    ("settled_secondary", r"settled historical secondary rate|current ad caps"),
    ("fill_available_room", r"available room in each approved market|mature evidence to fund|approved rollout placements"),
    ("outcome_definition", r"^(count|credit|use paid|use the first|divide audited)|^the audit|^the account counts|audited rate"),
    ("client_need", r"^the client (needs|asks)|^account note"),
    ("no_new_reports", r"assume no new reports"),
    ("menu", r"\bbundle\b|fixed booking options"),
    ("net_value_reservation", r"reservation|full-budget alternative"),
    ("quoted_block", r"complete block|no partial block|indivisible|quoted budget"),
    ("min_confirmed_outcomes", r"at least <N> confirmed outcomes before funding"),
    ("test_price", r"per arm|one-time fee|test fee|price per|fee of"),
    ("test", r"\b(a/b|test|experiment|compare|comparison|arm)\b"),
    ("video_opening", r"video|opening|timestamp|\bsecond\b|segment|<N>:<N>"),
    ("peer", r"\bpeer|competitor|similar compan"),
    ("language", r"language|spanish|english|translat|locali[sz]"),
    ("creative_brief", r"brief|new creative|storyboard"),
    ("tolerance", r"worst-case|best-case|tolerate|unresolved"),
    ("ineligible_explain", r"ineligible|not eligible|why .* (excluded|not)"),
    ("limit", r"limit|cap\b|ceiling|at or below|at or above|at most|no more than|require"),
]
RULE_HINT = re.compile(r"\b(require|at least|at most|no more than|limit|cap|ceiling|must|only|use the|"
                       r"do not|don't|never|within|budget|price|fee|before|after|assume|apply|treat)\b", re.I)
ASK_HINT = re.compile(r"^(which|what|where|how|can we|should|could|would|who|is |are |does |do |find|show|"
                      r"report|state|explain|recommend|propose|compare|put together|build|write|give|name|tell)", re.I)


def normalise(text: str, places: list[str], brands: list[str]) -> tuple[str, list[str]]:
    """Replace entities with slot tags in one left-to-right pass; slot values are kept in text order."""
    parts = [(r"\bad_\d+\b", "<AD>"), (r"\bscope_\d+\b", "<SCOPE>"), (r"\bdelivery_\d+\b", "<DELIVERY>"),
             (r"\bab-test_\d+\b", "<AB_TEST>")]
    for names, tag in ((brands, "<BRAND>"), (places, "<PLACE>")):
        if names:
            parts.append((r"(?<![\w<])(?:" + "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))
                          + r")(?![\w>])", tag))
    parts += [(DATE.pattern, "<DATE>"), (MONEY.pattern, "<USD>"), (PCT.pattern, "<PCT>"), (NUM.pattern, "<N>")]
    rx = re.compile("|".join(f"(?P<g{i}>{p})" for i, (p, _) in enumerate(parts)))
    slots: list[str] = []

    def f(m):
        slots.append(m.group(0))
        return parts[int(m.lastgroup[1:])][1]

    return re.sub(r"\s+", " ", rx.sub(f, text)).strip(), slots


def segment(question: str) -> list[str]:
    out = []
    for sent in SENT_SPLIT.split(question.strip()):
        out += [c.strip() for c in re.split(r";\s+", sent) if c.strip()]
    return out


def classify(sentence: str, success_event: str) -> str:
    toks = {t for t in success_event.lower().split("_") if len(t) > 2}
    words = set(re.findall(r"[a-z]+", sentence.lower()))
    if toks and len(toks & words) / len(toks) >= 0.6 and re.match(r"(count|credit|use|an?|one|each|the|only)\b", sentence, re.I):
        return "definition"
    if sentence.endswith("?") or ASK_HINT.match(sentence):
        return "ask"
    if RULE_HINT.search(sentence):
        return "rule"
    return "context"


def family_of(template: str) -> str | None:
    t = template.lower()
    for fam, rx in FAMILIES:
        if re.search(rx, t, re.I):
            return fam
    return None


@lru_cache(maxsize=1)
def load_registry() -> dict:
    if TEMPLATES_PATH.exists():
        return json.loads(TEMPLATES_PATH.read_text(encoding="utf-8"))
    return {}


def route(template: str, registry: dict) -> tuple[str, dict | None]:
    """exact | near | residual."""
    if template in registry:
        return "exact", registry[template]
    slotset = re.findall(r"<[A-Z_]+>", template)
    for key, frag in registry.items():
        if re.findall(r"<[A-Z_]+>", key) == slotset and difflib.SequenceMatcher(None, template, key).ratio() >= 0.9:
            return "near", frag
    return "residual", None


def adapt(case: dict, places: list[str], brands: list[str], registry: dict | None = None) -> list[dict]:
    registry = load_registry() if registry is None else registry
    out = []
    for text in segment(case["question"]):
        tmpl, slots = normalise(text, places, brands)
        kind = classify(text, case["success_event"])
        how, frag = route(tmpl, registry) if kind in ("rule", "ask") else ("n/a", None)
        out.append({"clause": Clause(text, kind), "template": tmpl, "slots": slots, "kind": kind,
                    "route": how, "fragment": frag})
    return out
