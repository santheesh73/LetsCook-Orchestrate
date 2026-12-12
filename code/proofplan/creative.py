"""Creative Module (deterministic part): video-segment evidence. Vision digests need an API key (pending)."""
from __future__ import annotations

import re

from .evidence import Evidence

VIDEO_ASK = re.compile(r"video|opening|timestamp|first (?:second|shot)|segment|hook|cut\b", re.I)


def ts(ms: int) -> str:
    s = ms / 1000
    whole = int(s)
    frac = f"{s - whole:.1f}"[1:] if abs(s - whole) > 1e-9 else ""
    return f"{whole // 60:02d}:{whole % 60:02d}{frac}"


def video_recommendation(ev: Evidence, case: dict, ad_ids: list[str]) -> tuple[list[dict], list[dict]]:
    """Open with the strongest later segment (CTA clicks per 100 playbacks at segment start)."""
    if not VIDEO_ASK.search(case["question"]):
        return [], []
    for ad in ad_ids:
        segs = ev.db.q(
            "SELECT v.* FROM video_segment_metrics v JOIN delivery_report d ON d.delivery_id=v.delivery_id "
            "JOIN case_scopes s ON s.scope_id=d.scope_id WHERE s.case_id=? AND d.ad_id=? AND v.reported_on<=? "
            "ORDER BY v.delivery_id, v.segment_start_ms", case["case_id"], ad, case["as_of"])
        if len(segs) < 2:
            continue
        first = segs[0]
        per = lambda s: (s["cta_clicks"] / s["playbacks_at_start"] * 100) if s["cta_clicks"] is not None and s["playbacks_at_start"] else None  # noqa: E731
        later = [s for s in segs[1:] if s["delivery_id"] == first["delivery_id"] and per(s) is not None]
        if not later or per(first) is None:
            continue
        best = max(later, key=per)
        ref = f"{ts(best['segment_start_ms'])}–{ts(best['segment_end_ms'])}"
        rec = {"ad_variant_id": ad, "element": "video opening", "reference": ref,
               "proposed_change": f"Open with the footage shown at {ref} instead of the current opening.",
               "reason": (f"That segment drew {best['cta_clicks']} CTA clicks from {best['playbacks_at_start']} playbacks "
                          f"({per(best):.2f} per 100) versus {per(first):.2f} per 100 in the current opening. "
                          f"What the shot shows needs the frame review (vision digest pending)."),
               "source_id": best["segment_report_id"]}
        return [rec], [{"source_id": best["segment_report_id"], "detail": f"CTA clicks per 100 playbacks for {ref} of {ad}."},
                       {"source_id": first["segment_report_id"], "detail": f"Opening segment baseline for {ad}."}]
    return [], []


def pick_sentence(copy: str, question: str) -> str:
    """The copy sentence sharing the most distinctive words with the question (ties: later sentence)."""
    sents = [x for x in re.split(r"(?<=[.!?])\s+", copy.strip()) if x]
    words = {w for w in re.findall(r"[a-z]{5,}", question.lower())}
    best = max(range(len(sents)), key=lambda i: (len(words & set(re.findall(r"[a-z]{5,}", sents[i].lower()))), i))
    return sents[best] if sents else copy


def copy_recommendation(ev: Evidence, ad_id: str | None, element: str, question: str = "") -> tuple[list[dict], list[dict]]:
    """Cite the exact line of copy or CTA the test would edit (no invented wording)."""
    if not ad_id or element not in ("copy wording", "CTA label", "image"):
        return [], []
    ad = ev.db.q("SELECT * FROM ads WHERE ad_id=?", ad_id)
    if element == "image":
        path = ad[0]["media_path"] if ad else ""
        if not path:
            return [], []
        rec = {"ad_variant_id": ad_id, "element": "image", "reference": path,
               "proposed_change": "Test one edited version of this image; keep copy, offer and audience unchanged.",
               "reason": "The image file is the asset the test would change; the visual detail needs the frame review "
                         "(vision digest pending).", "source_id": ad_id}
        return [rec], [{"source_id": ad_id, "detail": f"Creative asset {path}."}]
    line = (pick_sentence(ad[0]["ad_copy"] or "", question) if element == "copy wording" else ad[0]["cta"]) if ad else None
    if not line:
        return [], []
    rec = {"ad_variant_id": ad_id, "element": "primary copy" if element == "copy wording" else "CTA label",
           "reference": line,
           "proposed_change": "Test one rewritten version of this line; keep everything else in the ad unchanged.",
           "reason": "This is the exact line the test would change; the wording itself is for the client to approve.",
           "source_id": ad_id}
    return [rec], [{"source_id": ad_id, "detail": f"Current {element.split()[0]} line: {line[:120]}"}]


PEER_ASK = re.compile(r"peer|competitor|similar compan", re.I)
BRIEF_ASK = re.compile(r"\bbrief for (?:one|a|an|the)?\s*(?:new|next)\b|new (?:still-image |video |creative )", re.I)


def peer_recommendation(ev: Evidence, case: dict) -> tuple[list[dict], list[dict]]:
    """One idea from a peer creative, citing its exact copy line. Peer results are a benchmark only if the
    scope (country, platform, placement) matches a client scope, which is stated in the evidence note."""
    if not PEER_ASK.search(case["question"]):
        return [], []
    peers = ev.db.q("SELECT * FROM ads WHERE ad_source='peer' AND ad_id IN (SELECT ad_id FROM delivery_report WHERE "
                    "delivery_id IN ({})) ORDER BY ad_id".format(",".join("?" * len(re.findall(r"delivery_\d+", case["question"])))
                                                  or "''"), *re.findall(r"delivery_\d+", case["question"])) \
        if re.findall(r"delivery_\d+", case["question"]) else []
    if not peers:
        brand = next((b["brand"] for b in ev.db.q("SELECT DISTINCT brand FROM ads WHERE ad_source='peer' ORDER BY brand")
                      if b["brand"] and b["brand"].lower() in case["question"].lower()), None)
        peers = ev.db.q("SELECT * FROM ads WHERE ad_source='peer' AND brand=? ORDER BY ad_id LIMIT 1", brand) if brand else []
    if not peers or not (peers[0]["ad_copy"] or "").strip():
        return [], []
    peer = peers[0]
    line = peer["ad_copy"].strip()
    pd = ev.db.q("SELECT s.* FROM delivery_report d JOIN case_scopes s ON s.scope_id=d.scope_id WHERE d.ad_id=? ORDER BY d.delivery_id LIMIT 1",
                 peer["ad_id"])
    mine = ev.db.q("SELECT * FROM case_scopes WHERE case_id=? AND eligible=1 ORDER BY scope_id", case["case_id"])
    comparable = bool(pd) and any(m["country"] == pd[0]["country"] and m["channel"] == pd[0]["channel"] for m in mine)
    note = ("its market and placement match a client scope, but its goal and measurement window must also match "
            "before its results are used as a benchmark" if comparable else
            "its market or placement differs from the client scopes, so its performance is not a fair benchmark")
    rec = {"ad_variant_id": None, "element": "peer-inspired idea", "reference": line,
           "proposed_change": f"Test one idea borrowed from {peer['brand']}'s line, adapted to what the client can offer.",
           "reason": f"Peer results are context only: {note}.", "source_id": peer["ad_id"]}
    return [rec], [{"source_id": peer["ad_id"], "detail": f"Peer creative copy from {peer['brand']}: {line[:120]}"}]


def brief_recommendation(ev: Evidence, case: dict, base_ad: str | None) -> tuple[list[dict], list[dict]]:
    if not BRIEF_ASK.search(case["question"]):
        return [], []
    sc = ev.db.q("SELECT * FROM case_scopes WHERE case_id=? AND eligible=1 ORDER BY scope_id LIMIT 1", case["case_id"])
    ad = ev.db.q("SELECT * FROM ads WHERE ad_id=?", base_ad) if base_ad else []
    if not sc or not ad:
        return [], []
    s, a = sc[0], ad[0]
    fmt = "still image" if re.search(r"still|image", case["question"], re.I) else "video"
    lang = s["language"] or "the audience language"
    brief = (f"Brief for one new {fmt}: audience {s['audience']} in {s['region'] or s['country']} ({lang}, "
             f"{s['platform']} {s['channel']}). Objective: {case['objective'].replace('_', ' ')} on "
             f"{case['success_event'].replace('_', ' ')} while keeping {case['secondary_metric'].replace('_', ' ')} "
             f"{case['secondary_operator']} {float(case['secondary_limit_pct']):g}%. "
             f"Keep the current ad's message and CTA ({a['cta'] or 'no CTA label'}); the scene and headline are for the "
             f"client to approve after the creative review (vision digest pending).")
    rec = {"ad_variant_id": None, "element": "new creative brief", "reference": (a["ad_copy"] or "")[:200],
           "proposed_change": brief, "reason": "Built from the campaign's own scope, objective and current copy.",
           "source_id": a["ad_id"]}
    return [rec], [{"source_id": a["ad_id"], "detail": "Existing client creative the brief builds on."}]
