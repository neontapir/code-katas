"""Test harness for barcode.py: add (barcode, expected) rows to CASES."""

import sys

import pytest

# barcode.py reads sys.argv[1] at import time; hide pytest's args so it uses the hardcoded string.
sys.argv = sys.argv[:1]

import barcode_printer

CASES = [
    ("rgbrgbrgbr", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1),
]


@pytest.mark.parametrize(("code", "expected"), CASES)
def test_min_instructions(code, expected):
    assert barcode_printer.min_instructions(code) == expected


def test_min_sum_instructions():
    barcodes = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???

""".splitlines()
    instructions = barcode_printer.min_sum_instructions(barcodes)
    assert instructions == 16


def test_trailing_newline():
    assert barcode_printer.min_instructions("?rv\n") == 2


def test_part_1():
    with open("input.txt") as f:
        raw_input = f.readlines()
    instructions = barcode_printer.min_sum_instructions(raw_input)
    assert instructions == 7874


def test_part_2():
    with open("input.txt") as f:
        raw_input = f.read().replace("\n", "")
    instructions = barcode_printer.min_sum_instructions([raw_input])
    assert instructions < 0
