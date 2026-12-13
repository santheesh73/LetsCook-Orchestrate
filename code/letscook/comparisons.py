"""Comparison Module: analyzed A/B findings (numbers by code) and proposed tests (cost via calculators)."""
from __future__ import annotations

import re

from . import calculators as C
from . import media
from . import metrics as M
from .evidence import Evidence
from .planner import num

ANALYZED_ASK = re.compile(r"completed|finished|already ran|a/b|comparison|\barms?\b|test (?:showed|result)|experiment|"
                          r"\b(?:version|translation|translated|language)\b", re.I)
TEST_WORD = re.compile(r"\b(test|tests|experiment|a/b|follow-up|rerun|controlled)\b", re.I)
PROPOSE_VERB = re.compile(r"\b(propose|specify|draft|sketch|design|recommend|suggest|write|state|describe|plan|isolate|"
                          r"rerun|would run|you'd run)\b", re.I)
COST_CHECK = re.compile(r"\b(?:balance|budget|remaining \$?[\d,]+)\s+can\s+(?:buy|afford|cover)\b|\bcan we (?:buy|afford)\b|\bafford\b|"
                        r"fits? (?:in|within) the (?:balance|budget)|how much room|room remains", re.I)
EXPLICIT_TEST_ASK = re.compile(r"design (?:a|an|the) (?:\w+ )?(?:comparison|test|experiment)|what (?:a/b )?test\b|"
                               r"(?:next|follow-up) test need|part of the design|specify the (?:comparison|test)|"
                               r"draft (?:a|the) (?:\w+ )?test|sketch (?:a|the) (?:\w+ )?test", re.I)


TESTABLE_SWITCH = re.compile(r"testable (?:sentence|claim|statement)[^?]{0,260}\bswitch(?:ing)?\b", re.I)


class _Propose:
    """A proposed test is only produced when the question asks for one: in one sentence, a test noun plus a drafting
    verb or a cost/affordability check. 'Next flight', 'passes the tests' and starter tests do not count."""
    @staticmethod
    def search(q: str) -> bool:
        if EXPLICIT_TEST_ASK.search(q) or TESTABLE_SWITCH.search(q):
            return True
        q = re.sub(r"test[- ]mode|test(?:s|ing)? whether|test-?drive|test drive|starter tests?|unit tests?|"
                   r"(?:passes|pass|passed|passing) the tests?|if (?:we|the team|you) (?:test|run)\b[^.?!]*", "", q, flags=re.I)
        return any(TEST_WORD.search(sent) and (PROPOSE_VERB.search(sent) or COST_CHECK.search(sent))
                   for sent in re.split(r"(?<=[.?!])\s+", q))


PROPOSE_ASK = _Propose()
ELEMENTS = [(r"opening|timestamp|first (?:second|shot)|hook", "opening shot"),
            (r"sentence|copy|headline|caption|line|wording|message", "copy wording"),
            (r"\bcta\b|button|call to action", "CTA label"),
            (r"image|photo|still|thumbnail|artwork", "image"),
            (r"language|spanish|english|translat", "language"),
            (r"video", "video")]
DEFAULT_FIXED = ["audience", "placement", "offer", "CTA", "spend per arm"]


def ab_tests_for(ev: Evidence, case: dict) -> dict[str, list[dict]]:
    rows = ev.tools.ab_tests(case["case_id"], case["as_of"])
    out: dict[str, list[dict]] = {}
    for r in rows:
        out.setdefault(r["comparison_id"], []).append(r)
    return out


def _arm_stats(ev: Evidence, case: dict, rows: list[dict]):
    spend = 0.0
    outs, num_, den, pending, refs = 0, 0, 0, [], []
    for r in rows:
        d = ev.tools.delivery(r["delivery_id"])
        if d is None:  # not visible by the cutoff: pending, never zero
            pending += [f"outcomes for {r['delivery_id']}", f"{case['secondary_metric']} for {r['delivery_id']}"]
            continue
        cnt, osrc, ost, _ = ev.resolve_outcome(d["delivery_id"], case["success_event"], case["as_of"])
        n, de, ssrc, sst = ev.resolve_secondary(d["delivery_id"], case["secondary_metric"], case["as_of"])
        spend += d["spend_usd"]
        refs += [x for x in (d["delivery_id"], osrc, ssrc) if x]
        if ost != "confirmed":
            pending.append(f"outcomes for {d['delivery_id']}")
        else:
            outs += cnt
        if sst != "confirmed":
            pending.append(f"{case['secondary_metric']} for {d['delivery_id']}")
        else:
            num_ += n
            den += de
    pend_out = any(p.startswith("outcomes") for p in pending)
    pend_sec = any(not p.startswith("outcomes") for p in pending)
    rate = None if pend_sec or not den else num_ / den * 100
    return {"spend": spend, "outcomes": None if pend_out else outs, "rate": rate, "num": num_, "den": den,
            "pending": pending, "refs": refs, "deliveries": [r["delivery_id"] for r in rows]}


SCRIPTS = [("Telugu", 0x0C00, 0x0C7F), ("Devanagari", 0x0900, 0x097F), ("Tamil", 0x0B80, 0x0BFF),
           ("Bengali", 0x0980, 0x09FF), ("Arabic", 0x0600, 0x06FF), ("CJK", 0x4E00, 0x9FFF), ("Cyrillic", 0x0400, 0x04FF)]
LANG_SCRIPT = {"te": "Telugu", "hi": "Devanagari", "mr": "Devanagari", "ta": "Tamil", "bn": "Bengali", "ar": "Arabic",
               "zh": "CJK", "ja": "CJK", "ko": "CJK", "ru": "Cyrillic"}


def script_of(text: str) -> str:
    counts: dict[str, int] = {}
    for ch in text or "":
        for name, lo, hi in SCRIPTS:
            if lo <= ord(ch) <= hi:
                counts[name] = counts.get(name, 0) + 1
    return max(counts, key=counts.get) if counts else "Latin"


def _lang_info(ev: Evidence, arms: dict[str, list[dict]]) -> dict | None:
    """Catalog copy script per arm and the audience language setting of its scope."""
    info = {}
    for arm, rs in arms.items():
        d = ev.tools.delivery_language(rs[0]["delivery_id"])
        if d is None:
            continue
        copy = (ev.tools.ad(d["ad_id"]) or {"ad_copy": ""})["ad_copy"]
        info[arm] = {"script": script_of(copy), "scope_lang": d["language"] or ""}
    if len({v["script"] for v in info.values()}) < 2:
        return None
    return info


CATALOG_FIELDS = (("ad_copy", "ad copy"), ("cta", "CTA label"), ("media_path", "media asset"))


def catalog_diff(ev: Evidence, arms: dict[str, list[dict]], as_of: str) -> list[str] | None:
    """What really differs between the arms' ads: copy, CTA, media file, and (same file only) the playback window.
    Read from ads.sqlite and video_segment_metrics, never from the data's own changed_element note (a claim).
    None when an arm's ad cannot be read (then no single-element credit can be verified)."""
    seen = []
    for rs in arms.values():
        d = ev.tools.delivery(rs[0]["delivery_id"])
        ad = ev.tools.ad(d["ad_id"]) if d else None
        if ad is None:
            return None
        seen.append((ad, ev.tools.delivery_window(rs[0]["delivery_id"], as_of)))
    first = seen[0]
    diff: list[str] = []
    for ad, win in seen[1:]:
        for key, label in CATALOG_FIELDS:
            if (ad.get(key) or "") != (first[0].get(key) or "") and label not in diff:
                diff.append(label)
        if (ad.get("media_path") or "") == (first[0].get("media_path") or "") and win != first[1] and "playback window" not in diff:
            diff.append("playback window")
    return diff


def _fixed_list(text: str) -> list[str]:
    m = re.search(r"shared ([^.]+)\.", text)
    if not m:
        return []
    return [p.strip() for p in re.split(r",\s*(?:and\s+)?|\s+and\s+", m.group(1)) if p.strip()]


def _varied(rows: list[dict]) -> list[str]:
    text = rows[-1]["changed_element"]
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if re.search(r"\bchanged\b|\bdiffers?\b|\breplaced\b", s)]
    out = [re.sub(r"^(The |Arm B contains the change\.? )", "", s).rstrip(".") for s in sents[-1:]] or ["creative element"]
    m = re.search(r"\bchanged in both (.+)$", out[0])  # "changed in both A and B": two elements, listed separately
    parts = [p.strip() for p in re.split(r",\s*(?:and\s+)?|\s+and\s+", m.group(1))] if m else []
    return parts if len(parts) > 1 else out


def _arm_text(ev: Evidence, case: dict, cid: str, arm: str, rs: list[dict]) -> tuple[str, dict, list[dict]]:
    """One arm's sentence part, its stats, and the records it cites."""
    objective, op, lim = case["objective"], case["secondary_operator"], float(case["secondary_limit_pct"])
    st = _arm_stats(ev, case, rs)
    refs = [{"source_id": s, "detail": f"{cid} {arm} record."} for s in dict.fromkeys(st["refs"])]
    if st["outcomes"] is None:
        prim = "outcomes pending"
    elif objective == "cost_per_outcome":
        prim = f"${num(M.r2(st['spend'] / st['outcomes']))} per outcome" if st["outcomes"] else "no confirmed outcomes"
    elif objective == "max_confirmed_outcomes":
        prim = f"{st['outcomes']} confirmed outcomes"
    else:
        prim = f"{st['outcomes']} confirmed outcomes"
    if st["rate"] is None:
        sec = f"{case['secondary_metric'].replace('_', ' ')} pending"
    else:
        ok = M.meets(st["rate"], op, lim)
        sec = (f"{num(M.r2(st['rate']))}% {case['secondary_metric'].replace('_', ' ')} "
               f"({'met' if ok else 'missed'} the {num(lim)}% limit; {st['num']}/{st['den']})")
    return f"{arm}: ${num(M.r2(st['spend']))} spend, {prim}, {sec}", st, refs


def _attribution(ev: Evidence, case: dict, rows: list[dict], arms: dict) -> tuple[list[str], bool, str, bool]:
    """Varied elements, whether one change is isolated, the explanatory sentence, and whether assignment was randomized."""
    lang = _lang_info(ev, arms)
    text = " ".join(rows[0]["assignment_method"].split()).lower()
    randomized = "random" in text
    varied = _varied(rows)
    one_change = len(varied) == 1 and " and " not in varied[0] and "both" not in varied[0].lower()
    extra = f" {' and '.join(varied).capitalize()} both changed, so the result cannot be credited to one element." if len(varied) > 1 else ""
    if lang:
        names = {a: ("English/Latin-script" if v["script"] == "Latin" else v["script"]) for a, v in lang.items()}
        varied = ["ad copy language (" + " vs ".join(f"{a}: {n}" for a, n in names.items()) + ")"]
        one_change = True
        mismatch = [a for a, v in lang.items() if v["script"] != "Latin"
                    and LANG_SCRIPT.get(v["scope_lang"][:2].lower()) != v["script"]]
        if mismatch:
            one_change = False
            extra = (f" The {lang[mismatch[0]]['script']}-script copy was shown to an audience whose language setting is "
                     f"{lang[mismatch[0]]['scope_lang']}, so the result cannot be credited to the translation alone.")
        else:
            extra = " Copy language matches the audience language setting in the scope."
    diff = catalog_diff(ev, arms, case["as_of"])
    if diff is None or len(diff) != 1:
        one_change = False
        if diff:
            varied = [varied[0] if (lang and d == "ad copy") else d for d in diff]
            extra += (f" The arms' ads differ in {' and '.join(diff)}, so the result cannot be credited to a single element.")
        else:
            extra += (" The ad catalog and playback windows show no single verifiable difference between the arms, "
                      "so the changed element is not confirmed.")
    return varied, one_change, extra, randomized


def analyzed(ev: Evidence, case: dict) -> tuple[list[dict], list[dict]]:
    out, refs = [], []
    for cid, rows in ab_tests_for(ev, case).items():
        arms: dict[str, list[dict]] = {}
        for r in rows:
            arms.setdefault(r["arm_id"], []).append(r)
        if len(arms) < 2:
            continue
        parts, pooled = [], []
        for arm, rs in arms.items():
            part, st, arefs = _arm_text(ev, case, cid, arm, rs)
            refs += arefs
            parts.append(part)
            pooled.append(st)
        varied, one_change, extra, randomized = _attribution(ev, case, rows, arms)
        settled = all(not s["pending"] for s in pooled)
        level = ("isolated attribution" if randomized and settled and one_change else
                 "supported comparison" if randomized and settled else "descriptive")
        out.append({"status": "analyzed", "comparison_id": cid, "arms": list(arms), "varied": varied,
                    "held_fixed": _fixed_list(rows[0]["held_fixed"]) or ["audience", "placement"],
                    "finding": "; ".join(parts) + f". Evidence level: {level}.{extra}"})
        # REQ-C-CITE: the completed test is itself a source of this row's finding (worked plans cite the ab-test id)
        refs.append({"source_id": cid, "detail": f"Completed A/B test, {' vs '.join(arms)}, reported {max(r['reported_on'] for r in rows)}; "
                                                 "the arm results and evidence level in comparisons_json come from its deliveries."})
    return out, refs


def price_terms(question: str) -> tuple[float | None, float]:
    m = re.search(r"\$(\d[\d,]*(?:\.\d+)?)(?: of media)?[ -]per[ -]arm|\$(\d[\d,]*(?:\.\d+)?) (?:of media )?(?:for|per) each arm", question)
    price = float((m.group(1) or m.group(2)).replace(",", "")) if m else None
    f = re.search(r"one-time \$(\d[\d,]*(?:\.\d+)?)|\$(\d[\d,]*(?:\.\d+)?) (?:one-time|setup) fee", question)
    fee = float((f.group(1) or f.group(2)).replace(",", "")) if f else 0.0
    return price, fee


def _clip(text: str, n: int) -> str:
    text = " ".join(text.split()).rstrip(".")
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0].rstrip(",;:") + "..."


def ad_element(ad: dict | None) -> tuple[str, str]:
    """Element a test on this ad would vary, from the ad record and its vision digest: (label, what the current one shows).
    Labels use the worked proposals' vocabulary (opening shot, image, copy wording). Falls back to ("creative element", "")."""
    path = (ad or {}).get("media_path") or ""
    if path.endswith(".mp4"):
        seen = media.frame_detail(path, 0)
        return "opening shot", (_clip(seen.split(". ")[0], 80) if seen else "")
    if path.endswith(".jpg"):
        d = media.load().get(path) or {}
        return "image", (_clip(d["objects"][0], 70) if d.get("objects") else "")
    if (ad or {}).get("ad_copy"):
        return "copy wording", _clip(ad["ad_copy"].split(". ")[0], 80)
    return "creative element", ""


def proposed(case: dict, base_ad: str | None, allocations: list[dict], budget: float, ad_row: dict | None = None,
             terms: dict | None = None, allowance: float | None = None) -> dict:
    q = case["question"]
    element = next((name for rx, name in ELEMENTS if re.search(rx, q, re.I)), None)
    seen = ""
    if element is None:
        element, seen = ad_element(ad_row)
    sec = case["secondary_metric"].replace("_", " ")
    word = "at or below" if case["secondary_operator"] == "<=" else "at or above"
    goal = {"cost_per_outcome": "cost per qualifying outcome falls", "net_value": "net value per dollar rises",
            "max_confirmed_outcomes": "confirmed outcomes rise"}[case["objective"]]
    ad = base_ad or "the current ad"
    out = {"status": "proposed", "comparison_id": None,
           "arms": [f"Current {ad} {element}" + (f" ({seen})" if seen else ""), f"{ad} with a revised {element}" if seen else f"{ad} with the edited {element}"],
           "varied": [element], "held_fixed": [x for x in DEFAULT_FIXED if element.split()[0] not in x.lower()],
           "decision_rule": (f"Switch if {goal} and {sec} stays {word} {num(float(case['secondary_limit_pct']))}% "
                             f"after both arms settle; otherwise keep the current version.")}
    price, fee = (terms["price_per_arm"], terms["fee"]) if terms else price_terms(q)  # terms come from the parsed contract
    if price is not None:
        cost = C.test_cost(price, 2, fee)
        avail = C.available_for_test(budget, [a["allocation_usd"] for a in allocations])
        if allowance is not None:  # the brief's testing allowance caps test money whatever the rollout leaves unallocated
            avail = min(avail, allowance)
        out.update({"estimated_cost_usd": num(cost), "available_for_test_usd": num(avail),
                    "fits_budget": C.fits_budget(cost, avail)})
        if not out["fits_budget"]:
            out["shortfall_usd"] = num(C.shortfall(cost, avail))
    return out
