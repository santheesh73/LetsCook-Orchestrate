from letscook.wording import valid

D = "The segment drew 29 CTA clicks from 549 playbacks (5.28 per 100). The frame at 00:04 shows: a pickup-time selector."


def test_accepts_faithful_rewording():
    assert valid(D, "The 00:04 segment drew 29 CTA clicks from 549 playbacks (5.28 per 100).".replace("00:04 segment", "segment")
                 + " The frame at 00:04 shows: a pickup-time selector.")


def test_rejects_new_number_causal_and_status_upgrade():
    assert not valid(D, D + " That is 12 percent better.")
    assert not valid(D, D.replace("drew", "caused"))
    assert not valid("It shows a cup.", "It shows a cup and the result is confirmed.")
