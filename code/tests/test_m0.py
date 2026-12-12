import csv

import pytest

from proofplan.db import DATASET as DS
from proofplan.fingerprint import run_fingerprint
from proofplan.types import JSON_COLUMNS, OUTPUT_COLUMNS, validate_cell


def rows():
    with open(DS / "sample_output.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def test_header_matches_template():
    with open(DS / "output.csv", encoding="utf-8", newline="") as f:
        assert next(csv.reader(f)) == OUTPUT_COLUMNS


def test_sample_output_header():
    assert list(rows()[0].keys()) == OUTPUT_COLUMNS


@pytest.mark.parametrize("col", JSON_COLUMNS)
def test_all_37_cells_validate(col):
    rs = rows()
    assert len(rs) == 37
    for r in rs:
        validate_cell(col, r[col])


def test_fingerprint_stable():
    assert run_fingerprint() == run_fingerprint()
