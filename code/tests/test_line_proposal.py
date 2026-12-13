"""REQ-W1: a concrete replacement line is proposed for the line a test would change, only from the ad's own words (invented ads)."""
from letscook import creative, wording

COPY = "Order ahead in the Acme app and skip the queue at a participating store."


def stub(monkeypatch, line):
    monkeypatch.setenv("LETSCOOK_WORDING", "1")
    monkeypatch.setattr(wording.llm, "call_json", lambda *a, **k: {"line": line})


def test_a_faithful_line_is_used(monkeypatch):
    stub(monkeypatch, "Skip the queue: order ahead in the Acme app at a participating store.")
    assert wording.propose_line(COPY, COPY, None).startswith("Skip the queue")


def test_a_new_number_or_price_is_rejected(monkeypatch):
    stub(monkeypatch, "Order ahead in the Acme app and save 20% at a participating store.")
    assert wording.propose_line(COPY, COPY, None) is None


def test_an_unchanged_line_is_rejected(monkeypatch):
    stub(monkeypatch, COPY)
    assert wording.propose_line(COPY, COPY, None) is None


def test_a_new_brand_or_claim_is_rejected(monkeypatch):
    stub(monkeypatch, "Order ahead with Zenith, the best way to skip the queue.")
    assert wording.propose_line(COPY, COPY, None) is None


def test_no_proposal_when_wording_is_off(monkeypatch):
    monkeypatch.setenv("LETSCOOK_WORDING", "0")
    assert wording.propose_line(COPY, COPY, None) is None


def test_the_recommendation_shows_the_proposed_line(monkeypatch):
    stub(monkeypatch, "Skip the queue: order ahead in the Acme app at a participating store.")

    class T:
        @staticmethod
        def ad(_):
            return {"ad_copy": COPY, "cta": "Order now", "media_path": ""}

    class E:
        tools = T()
    recs, _ = creative.copy_recommendation(E(), "ad_x", "copy wording", "Suggest one wording change.")
    assert "Skip the queue" in recs[0]["proposed_change"] and recs[0]["reference"] == COPY
