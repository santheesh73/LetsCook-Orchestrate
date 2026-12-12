"""Creative Module (deterministic part): video-segment evidence. Vision digests need an API key (pending)."""
from __future__ import annotations

import re

from . import digests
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
        media = (ev.db.q("SELECT media_path FROM ads WHERE ad_id=?", ad) or [{}])[0].get("media_path")
        seen = digests.frame_detail(media, best["segment_start_ms"])
        look = (f'The frame at {ts(best["segment_start_ms"])} shows: {seen}' if seen
                else "What the shot shows needs the frame review (no digest for this asset).")
        rec = {"ad_variant_id": ad, "element": "video opening", "reference": ref,
               "proposed_change": f"Open with the footage shown at {ref} instead of the current opening.",
               "reason": (f"That segment drew {best['cta_clicks']} CTA clicks from {best['playbacks_at_start']} playbacks "
                          f"({per(best):.2f} per 100) versus {per(first):.2f} per 100 in the current opening. "
                          f"{look}"),
               "source_id": best["segment_report_id"]}
        return [rec], [{"source_id": best["segment_report_id"], "detail": f"CTA clicks per 100 playbacks for {ref} of {ad}."},
                       {"source_id": first["segment_report_id"], "detail": f"Opening segment baseline for {ad}."}]
    return [], []


SYNONYMS = {"verif": ("verif", "check", "confirm", "valid", "prove", "proof"), "offer": ("offer", "off", "discount", "deal", "save", "price", "free"),
            "price": ("price", "rs", "$", "cost", "save", "deal"), "deliver": ("deliver", "shipping", "arrive", "pickup", "pin code"),
            "return": ("return", "refund", "exchange"), "trust": ("trust", "secure", "guarantee", "safe", "easy"),
            "install": ("install", "download", "get the app", "app"), "start": ("start", "try", "begin", "first")}
ORDINALS = {"first": 0, "second": 1, "third": 2, "last": -1}
FOCUS_RE = re.compile(r"(?:sentence|line|copy|headline|caption|message|wording)s?\s+(?:about|on|covering|mentioning|that mentions)\s+"
                      r"(?:the\s+|our\s+)?([a-z][a-z\- ]{3,40}?)(?=[,.;?]|\s+and\b|\s+in\b|\s+for\b|$)", re.I)
FOCUS_ALT = re.compile(r"\b([a-z]{4,})[- ](?:message|sentence|line|copy|wording)\b(?:[- ](?:test|experiment|arm))?", re.I)
ORDINAL_RE = re.compile(r"\b(first|second|third|last)\s+(?:sentence|line)\b", re.I)


def split_sentences(copy: str) -> list[str]:
    return [x for x in re.split(r"(?<=[.!?])\s+", copy.strip()) if x]


def pick_sentence(copy: str, question: str) -> str:
    """The copy sentence the question is about: an ordinal ('second sentence'), a named focus ('sentence about
    verification', matched through a small synonym table), else the most word overlap. Always an exact substring."""
    sents = split_sentences(copy)
    if not sents:
        return copy
    om = ORDINAL_RE.search(question)
    if om:
        return sents[ORDINALS[om.group(1).lower()]]
    fm = FOCUS_RE.search(question) or FOCUS_ALT.search(question)
    if fm:
        focus = fm.group(1).lower().strip()
        stems = {focus[:6]}
        for key, syn in SYNONYMS.items():
            if focus.startswith(key[:5]) or key in focus:
                stems.update(syn)
        scored = [(sum(1 for st in stems if st in sn.lower()), i) for i, sn in enumerate(sents)]
        top = max(scored)
        if top[0] > 0:
            return sents[top[1]]
    words = {w for w in re.findall(r"[a-z]{5,}", question.lower())}
    best = max(range(len(sents)), key=lambda i: (len(words & set(re.findall(r"[a-z]{5,}", sents[i].lower()))), i))
    return sents[best]


def copy_recommendation(ev: Evidence, ad_id: str | None, element: str, question: str = "") -> tuple[list[dict], list[dict]]:
    """Cite the exact line of copy or CTA the test would edit (no invented wording)."""
    if not ad_id or element not in ("copy wording", "CTA label", "image"):
        return [], []
    ad = ev.db.q("SELECT * FROM ads WHERE ad_id=?", ad_id)
    if element == "image":
        path = ad[0]["media_path"] if ad else ""
        if not path:
            return [], []
        seen = digests.image_detail(path)
        rec = {"ad_variant_id": ad_id, "element": "image", "reference": path,
               "proposed_change": "Test one edited version of this image; keep copy, offer and audience unchanged.",
               "reason": ("The image file is the asset the test would change. It shows " + seen if seen else
                          "The image file is the asset the test would change; no digest exists for it."),
               "source_id": ad_id}
        return [rec], [{"source_id": ad_id, "detail": f"Creative asset {path}."}]
    line = (pick_sentence(ad[0]["ad_copy"] or "", question) if element == "copy wording" else ad[0]["cta"]) if ad else None
    if not line:
        return [], []
    om = ORDINAL_RE.search(question) if element == "copy wording" else None
    label = f"{om.group(1).lower()} sentence of the copy" if om else ("primary copy" if element == "copy wording" else "CTA label")
    rec = {"ad_variant_id": ad_id, "element": label,
           "reference": line,
           "proposed_change": "Test one rewritten version of this line; keep everything else in the ad unchanged.",
           "reason": "This is the exact line the test would change; the wording itself is for the client to approve.",
           "source_id": ad_id}
    return [rec], [{"source_id": ad_id, "detail": f"Current {element.split()[0]} line: {line[:120]}"}]


COPY_CHANGE_ASK = re.compile(r"\b(?:wording|copy|headline|sentence|line|caption)\s+(?:change|edit|tweak|fix)\b|\b(?:rewrite|reword)\b", re.I)
PEER_ASK = re.compile(r"peer|competitor|similar compan", re.I)
BRIEF_ASK = re.compile(r"\bbrief for (?:one|a|an|the)?\s*(?:new|next)\b|new (?:still-image |video |creative )", re.I)


IDEA_RULES = [
    (re.compile(r"(?:Rs\.?|\u20b9|\$|\u00a3|\u20ac)\s?\d[\d,]*(?:\.\d+)?|\b\d{1,3}\s?%\s?off\b|\bup to \d{1,3}\s?%|\bstarting (?:at|from)\b", re.I),
     "State one concrete offer up front, as the peer does with"),
    (re.compile(r"\b(?:through|until|by|ends|valid(?: till| until| through)?)\b[^.!?]*\b(?:20\d\d|January|February|March|April|May|June|July|August|September|October|November|December|today|tonight)\b|\btoday only\b|\blimited time\b", re.I),
     "Add a dated deadline to the offer, as the peer does with"),
    (re.compile(r"[\u2705\u2714\u2611]"), "Show the reassurances as a short checklist, as the peer does with"),
    (re.compile(r"\?"), "Open with a question the viewer can answer in one word, as the peer does with"),
    (re.compile(r"\b(?:world's|best|clearest|most|#1|number one|top-rated|award-winning)\b", re.I),
     "Lead with one clear product claim in plain words, as the peer does with"),
]


def peer_idea(copy: str, cta: str | None) -> tuple[str, str]:
    """(idea, exact quoted detail) taken from the peer's own copy: the first rule that matches wins."""
    sents = split_sentences(copy)
    for rx, lead in IDEA_RULES:
        for sn in sents:
            m = rx.search(sn)
            if m:
                return f"{lead} \u201c{sn}\u201d", sn
    if cta:
        return f"Use a direct action label like the peer's CTA \u201c{cta}\u201d", cta
    return f"Lead with one short, plain first line like the peer's \u201c{sents[0]}\u201d", sents[0]


def peer_comparability(ev: Evidence, case: dict, peer: dict, ref_delivery: str | None) -> tuple[bool, str]:
    """Benchmark only if goal, audience, market/placement and window all match (each stated with its reason)."""
    q = ("SELECT d.delivery_id, d.delivery_date, s.* FROM delivery_report d JOIN case_scopes s ON s.scope_id=d.scope_id "
         "WHERE d.ad_id=? " + ("AND d.delivery_id=? " if ref_delivery else "") + "ORDER BY d.delivery_date, d.delivery_id LIMIT 1")
    pd = ev.db.q(q, *([peer["ad_id"], ref_delivery] if ref_delivery else [peer["ad_id"]]))
    mine = ev.db.q("SELECT * FROM case_scopes WHERE case_id=? AND eligible=1 ORDER BY scope_id", case["case_id"])
    if not pd or not mine:
        return False, "no delivery record ties the peer to a client scope, so goal, audience and window cannot be matched"
    p = pd[0]
    goal_rows = ev.db.q("SELECT 1 FROM outcome_reports WHERE delivery_id=? AND event=? LIMIT 1", p["delivery_id"], case["success_event"])
    checks = {
        "goal": (bool(goal_rows), "its reported outcome is the same event as the client's" if goal_rows else
                 f"it does not report the client's goal event ({case['success_event'].replace('_', ' ')})"),
        "audience": (any(m["audience"] == p["audience"] and m["country"] == p["country"] for m in mine),
                     "its audience and country match a client scope" if any(m["audience"] == p["audience"] and m["country"] == p["country"] for m in mine)
                     else f"its audience ({p['audience']}, {p['country']}) differs from the client scopes"),
        "placement": (any(m["channel"] == p["channel"] and m["platform"] == p["platform"] for m in mine),
                      "its platform and channel match a client scope" if any(m["channel"] == p["channel"] and m["platform"] == p["platform"] for m in mine)
                      else f"its placement ({p['platform']} {p['channel']}) differs from the client scopes"),
        "window": (p["delivery_date"] <= case["as_of"],
                   "its delivery window ends on or before the cutoff" if p["delivery_date"] <= case["as_of"]
                   else "its delivery is dated after the cutoff"),
    }
    ok = all(v[0] for v in checks.values())
    return ok, "; ".join(f"{k}: {v[1]}" for k, v in checks.items())


def peer_recommendation(ev: Evidence, case: dict) -> tuple[list[dict], list[dict]]:
    """One concrete idea from a named peer ad, citing its exact copy and a comparable/not-comparable verdict."""
    if not PEER_ASK.search(case["question"]):
        return [], []
    dels = re.findall(r"delivery_\d+", case["question"])
    peers, ref_delivery = [], None
    for d in dels:
        peers = ev.db.q("SELECT a.* FROM ads a JOIN delivery_report d ON d.ad_id=a.ad_id WHERE a.ad_source='peer' AND d.delivery_id=? "
                        "ORDER BY a.ad_id", d)
        if peers:
            ref_delivery = d
            break
    if not peers:
        brand = next((b["brand"] for b in ev.db.q("SELECT DISTINCT brand FROM ads WHERE ad_source='peer' ORDER BY brand")
                      if b["brand"] and b["brand"].lower() in case["question"].lower()), None)
        peers = ev.db.q("SELECT * FROM ads WHERE ad_source='peer' AND brand=? ORDER BY ad_id LIMIT 1", brand) if brand else []
    if not peers or not (peers[0]["ad_copy"] or "").strip():
        return [], []
    peer = peers[0]
    idea, detail = peer_idea(peer["ad_copy"].strip(), peer.get("cta"))
    ok, why = peer_comparability(ev, case, peer, ref_delivery)
    verdict = "comparable" if ok else "not comparable"
    rec = {"ad_variant_id": None, "element": "peer-inspired idea", "reference": detail,
           "proposed_change": f"{idea} \u2014 adapt it to what the client can offer and test it as one change.",
           "reason": f"Peer ad {peer['ad_id']} ({peer['brand']}) is {verdict} as a benchmark: {why}. Its results are context only.",
           "source_id": peer["ad_id"]}
    return [rec], [{"source_id": peer["ad_id"], "detail": f"Peer creative ({peer['brand']}) copy: {detail[:120]}"}]


TESTABLE_ASK = re.compile(r"testable (?:sentence|claim|statement)|claim we can (?:make|test)|sentence (?:that )?(?:tells|states|says)", re.I)


def testable_sentence(case: dict, ad: str, scope: str, ci: dict, funded_amount) -> tuple[list[dict], list[dict]]:
    """A claim rendered from confirmed facts only: names the ad and its measured result and what would justify a switch."""
    if not TESTABLE_ASK.search(case["question"]) or ci.get("pv") is None or ci.get("pstatus") != "confirmed":
        return [], []
    metric = case["secondary_metric"].replace("_", " ")
    op, lim = case["secondary_operator"], f"{float(case['secondary_limit_pct']):g}"
    unit = {"cost_per_outcome": f"${ci['pv']:g} per qualifying outcome"}.get(case["objective"], f"{ci['pv']:g}")
    rate = f"{ci['rate']:g}%" if ci.get("rate") is not None else "n/a"
    sentence = (f"Testable claim: {ad} in {scope} delivered {ci['outcomes']} confirmed "
                f"{case['success_event'].replace('_', ' ')} outcomes at {unit} with {metric} at {rate} "
                f"(limit {op} {lim}%); switch the copy only if the new arm lowers cost per outcome and keeps {metric} "
                f"{op} {lim}% after both arms settle.")
    rec = {"ad_variant_id": ad, "element": "testable sentence", "reference": f"{ad} in {scope}",
           "proposed_change": sentence,
           "reason": "Every figure is a settled result at the cutoff, taken from the cited delivery and reports.",
           "source_id": ci["sources"][0] if ci.get("sources") else ad}
    return [rec], []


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
