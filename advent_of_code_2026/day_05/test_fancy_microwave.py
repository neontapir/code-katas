"""Tests for fancy_microwave.py: add (buttons, expected) rows to CASES."""

import fancy_microwave
import pytest

CASES = [
    (["[6]", "[4]"], 64),
    (["[7]", "[*3]"], 21),
    (["[8]", "[/6]"], 1),
    (["[8]", "[1]", "[/6]"], 13),
    (["[3]", "[3->9]"], 9),
    (["[3]", "[7]", "[oct]"], 45),
    (["[oct]"], 0),
    (["[2]", "[1]", "[bksp]"], 2),
    (["[2]", "[bksp]"], 0),
    (["[2]", "[bksp]", "[bksp]"], 0),
]

CASES_2 = [
    (["[9]", "[*9]", "[/2]"], {0, 2, 4, 9, 36, 40, 49, 81, 99, 729, 819, 891, 999}),
    (
        ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"],
        {
            0,
            1,
            2,
            4,
            5,
            8,
            9,
            11,
            13,
            36,
            40,
            49,
            81,
            89,
            99,
            119,
            121,
            143,
            729,
            819,
            891,
            999,
        },
    ),
]


@pytest.mark.parametrize(("buttons", "expected"), CASES)
def test_apply_sequence(buttons, expected):
    assert fancy_microwave.apply_button_sequence(buttons, 0) == expected


@pytest.mark.parametrize(("buttons", "expected"), CASES_2)
def test_permutations(buttons, expected):
    assert (
        fancy_microwave.find_achievable_values_by_button_count(buttons, 3, 0)
        == expected
    )


def test_find_possible_values():
    assert fancy_microwave.find_possible_values(["[9]", "[1]"]) == {
        0,
        1,
        9,
        11,
        19,
        91,
        99,
        111,
        119,
        191,
        199,
        911,
        919,
        991,
        999,
        1111,
        1119,
        1191,
        1199,
        1911,
        1919,
        1991,
        1999,
        9111,
        9119,
        9191,
        9199,
        9911,
        9919,
        9991,
        9999,
    }


def test_part_1():
    part_1_values = fancy_microwave.find_achievable_values_by_button_count(fancy_microwave.BUTTONS, 3, 0)
    assert 26341 == sum(part_1_values)


def test_part_2():
    part_2_values = fancy_microwave.find_possible_values(fancy_microwave.BUTTONS)
    assert 40190719 == sum(part_2_values)
