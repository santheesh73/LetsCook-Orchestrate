"""REQ-PF6: a placement-fit reason is a readable sentence: what the requirement asks for and what the checked ad lacks (invented case)."""
from __future__ import annotations

from letscook import fit


def _chk(facet, value, why, ok=False, text="", absent=False):
    return {"facet": facet, "value": value, "text": text or value, "why": why, "ok": ok, "absent": absent}


RES = {"status": "ok", "fits": {
    "ad_7": {"fits": False, "checks": [_chk("visual", "lighthouse at dusk", "no verified quote"),
                                       _chk("visual", "lighthouse at dusk", "no verified quote")]},
    "ad_8": {"fits": False, "checks": [_chk("cta", "Reserve", "CTA is 'Learn more'")]},
}}


def test_reason_names_what_is_required_and_what_the_ad_lacks():
    s = fit.sentence(RES)
    assert "no verified quote" not in s
    assert "lighthouse at dusk" in s and "ad_7" in s
    assert "Reserve" in s and "Learn more" in s


def test_repeated_reasons_are_said_once():
    assert fit.sentence(RES).count("lighthouse at dusk") == 1
