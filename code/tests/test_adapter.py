import csv
import json
from pathlib import Path

from proofplan.adapter import classify, normalise, segment
from proofplan.db import DATASET as DS
from proofplan.scanner import scan


def cases():
    with open(DS / "marketing_requests.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def test_normalise_keeps_slot_values():
    t, slots = normalise("Fund ad_12 in Seattle with $60 under a 10% limit by 2026-05-01 for 20 orders.",
                         ["Seattle"], ["Nike"])
    assert t == "Fund <AD> in <PLACE> with <USD> under a <PCT> limit by <DATE> for <N> orders."
    assert slots == ["ad_12", "Seattle", "$60", "10%", "2026-05-01", "20"]


def test_segment_and_classify():
    s = segment("Which ad should lead? Require at least 9 confirmed outcomes before funding. Count each order once.")
    assert len(s) == 3
    assert classify(s[0], "x") == "ask" and classify(s[1], "x") == "rule"


def test_registry_scanner_agreement_on_min_outcomes():
    reg = json.loads((Path(__file__).resolve().parents[1] / "proofplan" / "templates.json").read_text(encoding="utf-8"))
    tmpl = [t for t, v in reg.items() if v["family"] == "min_confirmed_outcomes"]
    assert tmpl
    for c in cases():
        has_clause = "before funding an unproven option" in c["question"]
        has_constraint = any(x["type"] == "min_confirmed_outcomes" for x in scan(c)["constraints"])
        assert has_clause == has_constraint, c["case_id"]


def test_registry_scanner_agreement_on_menu_and_blocks():
    for c in cases():
        mode = scan(c)["allocation"]["mode"]
        q = c["question"].lower()
        assert (mode == "menu") == ("fixed booking options" in q), c["case_id"]
        if "no partial block" in q:
            assert mode == "quoted_block", c["case_id"]
