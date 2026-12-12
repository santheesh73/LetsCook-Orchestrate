from proofplan import calculators as C


def test_max_tolerable_failures():
    assert C.max_tolerable_failures(2, 100) == {"total": 2, "additional": 2}
    assert C.max_tolerable_failures(10, 40, current_failures=1) == {"total": 4, "additional": 3}
    assert C.max_tolerable_failures(8, 25) == {"total": 2, "additional": 2}        # inclusive at limit
    assert C.max_tolerable_failures(92, 17, ">=")["total"] == 1                     # 16/17 = 94.1% >= 92


def test_rate_bounds_case_shape():
    assert C.rate_bounds(0, 2, 100) == (0.0, 2.0)


def test_test_cost_budget_timing():
    cost = C.test_cost(35, 2, 20)
    assert cost == 90
    avail = C.available_for_test(200, [60, 60, 20])
    assert avail == 60 and not C.fits_budget(cost, avail) and C.shortfall(cost, avail) == 30
    assert C.fits_budget(60, 60)
    t = C.test_timing("2026-03-01", 7, 3, "2026-03-10")
    assert t == {"result_ready_on": "2026-03-11", "fits_deadline": False}
    assert C.test_timing("2026-03-01", 7, 2, "2026-03-10")["fits_deadline"]


def test_projection_and_shares():
    assert C.projected_outcomes_per_arm(150, 150, 11) == 11
    assert C.projected_outcomes_per_arm(135, 1024.2, 220) == 28   # 28.998 floors
    assert C.share_reaching(3, 40) == 7.5 and C.share_reaching(1, 0) is None


def test_room_stress_cushion_per100():
    assert C.expansion_room(77, 70) == 7 and C.expansion_room(77, 90) == 0
    assert C.stress(4, 100) == 5.0 and round(C.stress(4, 100, mode="new_observation"), 2) == 4.95
    assert C.cushion_pp(7.14, 8) == 0.86 and C.cushion_pp(94.12, 92, ">=") == 2.12
    assert C.per_100(9, 40) == 22.5
