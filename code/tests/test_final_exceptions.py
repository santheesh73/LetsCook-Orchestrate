"""Pins for the two defects the final no-cache run exposed (EX-9, EX-10). Invented inputs, no model call, no dataset rows."""
import pytest

from letscook import llm
from letscook.parse import quote_supports


def test_ex9_cost_guard_projects_in_flight_spend_over_the_finished_cases():
    # EX-9: spend counts calls of workers still mid-case, so after 1 finished case of 500 the projection is wildly high
    # and the guard raises although the real total is far lower. Pinned as current behaviour; the run still drains every
    # future, so every checkpoint is written before the process exits 3.
    with pytest.raises(llm.CostGuard):
        llm.cost_guard(spent=2.5, done=1, total=500)
    llm.cost_guard(spent=2.5, done=100, total=500)  # 12.50 projected: under the 60.00 default, no raise


def test_ex10_quote_for_a_booking_without_a_count_is_accepted_when_it_is_any_exact_piece_of_the_request():
    # EX-10: when the model reads a booking but names no max_bookings, _need("booking") asks for no number, so ANY exact
    # sentence of the request "supports" it. An invented request: the quote below says nothing about booking.
    source = "Acme runs two ad variants. Choose the best placement for the budget. Report the result."
    reading = {"mode": "quoted_block", "max_bookings": None, "allow_partial": False}
    assert quote_supports("booking", reading, "Report the result.", [source]) is True
    assert quote_supports("booking", reading, "A sentence that is not in the request.", [source]) is False
    # with a count the quote must carry it (the guard that does work)
    counted = {"mode": "quoted_block", "max_bookings": 1, "allow_partial": False}
    assert quote_supports("booking", counted, "Report the result.", [source]) is False
    assert quote_supports("booking", counted, "Acme runs two ad variants.", [source]) is False  # 'two' is not 1
