"""Pins for the two defects the final no-cache run exposed (EX-9, EX-10). Invented inputs, no model call, no dataset rows."""
import pytest

from letscook import llm
from letscook.parse import quote_supports


def test_ex9_cost_guard_ignores_the_projection_until_enough_cases_have_finished():
    # EX-9 fixed: spend counts calls of workers still mid-case, so the first projections are inflated. The guard now waits for
    # MIN_CASES finished cases (in-flight share is then at most workers / MIN_CASES) before it projects.
    llm.cost_guard(spent=2.5, done=1, total=500)  # real total far lower: must not raise
    llm.cost_guard(spent=2.5, done=llm.GUARD_MIN_CASES - 1, total=500)
    llm.cost_guard(spent=2.5, done=100, total=500)  # 12.50 projected: under the 60.00 default
    with pytest.raises(llm.CostGuard):  # a genuine overrun is still stopped once the projection is trustworthy
        llm.cost_guard(spent=30.0, done=llm.GUARD_MIN_CASES, total=500)


def test_ex10_a_booking_reading_without_a_count_needs_a_quote_with_a_booking_cue():
    # EX-10 fixed: when the model reads a booking but names no max_bookings, the quote must still carry a booking cue
    # (block, reservation, option, bundle, menu, book...). An invented request: the first quote says nothing about booking.
    source = "Acme runs two ad variants. Choose the best placement for the budget. Report the result. Each option can be booked at most once."
    reading = {"mode": "menu", "max_bookings": None, "allow_partial": False}
    assert quote_supports("booking", reading, "Report the result.", [source]) is False
    assert quote_supports("booking", reading, "Each option can be booked at most once.", [source]) is True
    assert quote_supports("booking", reading, "A sentence that is not in the request.", [source]) is False
    # with a count the quote must carry it (the guard that does work)
    counted = {"mode": "quoted_block", "max_bookings": 1, "allow_partial": False}
    assert quote_supports("booking", counted, "Report the result.", [source]) is False
    assert quote_supports("booking", counted, "Acme runs two ad variants.", [source]) is False  # 'two' is not 1
