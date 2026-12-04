"""Tests for barcode2.py: add (barcode, expected) rows to CASES."""

import barcode2
import pytest

CASES = [
    ("rgbrgbrgbr", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1),
    ("", 0),
    ("rgrg", 2),
    ("rbgrrbgr", 4),  # r repeats across slots 0 and 3: still valid
]


@pytest.mark.parametrize(("code", "expected"), CASES)
def test_min_instructions(code, expected):
    assert barcode2.min_instructions_to_print_barcode(code) == expected


def test_min_sum_instructions():
    barcodes = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???

""".splitlines()
    assert barcode2.min_sum_instructions(barcodes) == 16


def test_read_lines(tmp_path):
    f = tmp_path / "in.txt"
    f.write_text("?rv\nrgb\n")
    assert barcode2.read_lines(f) == ["?rv", "rgb"]


def test_read_single(tmp_path):
    f = tmp_path / "in.txt"
    f.write_text("?rv\nrgb\n")
    assert barcode2.read_single(f) == ["?rvrgb"]


def test_long_barcode_is_fast_enough():
    assert barcode2.min_instructions_to_print_barcode("rg" * 50_000) == 2


def test_part_1():
    assert barcode2.min_sum_instructions(barcode2.read_lines("input.txt")) == 7874


def test_part_2():
    assert barcode2.min_sum_instructions(barcode2.read_single("input.txt")) == 1772
