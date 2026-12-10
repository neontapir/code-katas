import lights_grid
import pytest
from pathlib import Path

SAMPLE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def test_parse():
    graph = lights_grid.parse_input(SAMPLE)
    assert graph
    assert graph["7"] == {"5", "8"}


def test_find_corners():
    graph = lights_grid.parse_input(SAMPLE)
    corners = lights_grid.find_corners(graph)
    assert "4" in corners


def test_distances():
    graph = lights_grid.parse_input(SAMPLE)
    distances = lights_grid.distances(graph, "4")  # pick a corner
    assert 4 == distances["7"]
    assert 2 == distances["6"]


def test_find_center():
    graph = lights_grid.parse_input(SAMPLE)
    assert "6" == lights_grid.find_center(graph)


def test_part_1():
    graph = lights_grid.parse_input(Path("input.txt").read_text())
    assert "596" == lights_grid.find_center(graph)


def test_assign_coords():
    graph = lights_grid.parse_input(SAMPLE)
    coords = lights_grid.assign_coordinates(graph, "4", "2")
    assert (2, 2) == coords["7"]
    assert (2, 0) == coords["3"]
    assert (1, 1) == coords["6"]
    assert (0, 0) == coords["4"]


def test_fit_mapping():
    graph = lights_grid.parse_input(SAMPLE)
    coords = lights_grid.assign_coordinates(graph, "4", "2")
    placements = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    (x0, ax, bx), (y0, ay, by) = lights_grid.fit_mapping(coords, placements)
    assert (10, 1, 0) == (x0, ax, bx)
    assert (20, 0, 1) == (y0, ay, by)


def test_place():
    graph = lights_grid.parse_input(SAMPLE)
    coords = lights_grid.assign_coordinates(graph, "4", "2")
    placements = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    mapping = lights_grid.fit_mapping(coords, placements)
    assert (12, 22) == lights_grid.place(coords, mapping, "7")


def test_part_2():
    graph = lights_grid.parse_input(Path("input.txt").read_text())
    corners = lights_grid.find_corners(graph)
    a = min(corners)  # pick an arbitrary corner as the upper left
    dist_a = lights_grid.distances(graph, a)
    # find an adjacent corner
    b = min(corners - {a}, key=lambda corner: dist_a[corner])

    coords = lights_grid.assign_coordinates(graph, a, b)
    placements = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    mapping = lights_grid.fit_mapping(coords, placements)
    assert (46, 58) == lights_grid.place(coords, mapping, "2026")
