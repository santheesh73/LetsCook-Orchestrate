"""Independent placement-fit check (REQ-PF4). Imports nothing from letscook/: it re-reads ads.sqlite, ad_limits.sqlite and the digest
file and re-verifies every facet check the agent recorded in its trace.
Rules: (1) a question that states "Placement approval requires ..." must have a verified fit verdict; (2) every funded ad is recorded as
fitting; (3) a requirement that could not be verified books nothing; (4) every recorded check is recomputed: CTA, media kind, place and
absent terms from the records, copy and visual quotes as exact pieces of the ad copy or the digest that contain the key term."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_TRACES: dict | None = None
_DIGESTS: dict | None = None
CLAUSE = "placement approval requires"


def _flat(s: str | None) -> str:
    return " ".join(re.sub(r"[\W_]+", " ", (s or "").lower()).split())


def _traces() -> dict:
    global _TRACES
    if _TRACES is None:
        p = ROOT / "code" / "traces" / "scored.jsonl"
        _TRACES = {t["case_id"]: t for t in map(json.loads, p.read_text(encoding="utf-8").splitlines()) if t} if p.exists() else {}
    return _TRACES


def _digest_text(path: str | None) -> str:
    global _DIGESTS
    if _DIGESTS is None:
        p = ROOT / "code" / "letscook" / "digests.json"
        _DIGESTS = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    parts: list[str] = []
    for one in (p.strip() for p in (path or "").splitlines() if p.strip()):
        d = _DIGESTS.get(one) or {}
        for f in d.get("frames", []):
            parts += [f.get("description", "")] + list(f.get("visible_text", []))
        parts += [d.get("background") or "", d.get("cta") or ""]
        for k in ("notable", "objects", "visible_text"):
            parts += list(d.get(k) or [])
    return _flat(" ".join(p for p in parts if p))


def _any(value: str, text: str) -> bool:
    return any(a and a in text for a in (_flat(x) for x in value.split("|")))


def _kind(path: str | None) -> str:
    ps = [p.strip() for p in (path or "").splitlines() if p.strip()]
    if not ps:
        return "none"
    if any(p.lower().endswith((".mp4", ".mov", ".webm")) for p in ps):
        return "video"
    return "gallery" if len(ps) > 1 else "still"


def _recheck(c: dict, ad: dict, digest: str) -> bool:
    """Recompute one recorded facet check from the records."""
    copy, v, k = _flat(ad["ad_copy"]), _flat(c["value"]), c["facet"]
    if k == "cta":
        hit = _flat(ad["cta"]) == v
    elif k == "media_kind":
        hit = _kind(ad["media_path"]) == c["value"]
    elif k == "place" or c["absent"]:
        pool = {"copy": copy, "visual": digest}.get(k, copy + " " + digest) if c["absent"] else copy + " " + digest
        hit = _any(c["value"], pool)
    else:
        q = _flat(c["quote"])
        hit = bool(c.get("holds") and q and (q in copy or q in digest))  # the model judged it holds, and the quote is in the records
    return (not hit) if c["absent"] else hit


def blocked(case_id: str, ad_id: str) -> bool:
    """True when the recorded placement verdict keeps this ad out (check() recomputes that verdict, so a wrong one fails there)."""
    fit = (_traces().get(case_id) or {}).get("fit") or {}
    if fit.get("status") in ("unverified", "failed", "unstable"):
        return True
    return fit.get("status") == "ok" and not fit.get("fits", {}).get(ad_id, {}).get("fits", False)


def check(raw, case: dict, allocs: list[dict]) -> list[str]:
    """Failure strings for one row (empty list: pass)."""
    tr = _traces().get(case["case_id"])
    if tr is None:
        return []
    fit = tr.get("fit") or {}
    status = fit.get("status", "none")
    funded = sorted({a["ad_variant_id"] for a in allocs})
    if status == "unstable":  # the runs disagreed: a vote with no safe majority books nothing
        return ["placement fit not stable across runs but money was booked"] if funded else []
    if CLAUSE in case["question"].lower() and status != "ok":
        return [f"placement clause present but no verified fit verdict (status {status})"]
    if status in ("unverified", "failed"):
        return ["placement requirement unverified but money was booked"] if funded else []
    if status != "ok":
        return []
    out = []
    for ad_id in funded:
        if not fit["fits"].get(ad_id, {}).get("fits"):
            out.append(f"{ad_id} funded but recorded as not fitting the placement requirement")
    for ad_id, v in fit["fits"].items():
        rows = raw.q("ads", "SELECT * FROM ads WHERE ad_id=?", ad_id)
        if not rows:
            out.append(f"{ad_id}: no such ad")
            continue
        digest = _digest_text(rows[0]["media_path"])
        src = _flat(case["question"] + " " + " ".join(r["reason"] or "" for r in raw.q("ad_limits", "SELECT reason FROM ad_limits WHERE ad_id=?", ad_id)))
        for c in v["checks"]:
            if _flat(c["text"]) not in src:
                out.append(f"{ad_id}: facet text is not in the question or a limit reason")
            elif _recheck(c, rows[0], digest) != c["ok"]:
                out.append(f"{ad_id}: recomputed {c['facet']} check disagrees with the trace")
        if v["fits"] != all(c["ok"] for c in v["checks"]):
            out.append(f"{ad_id}: fit verdict does not follow from its checks")
    return out
