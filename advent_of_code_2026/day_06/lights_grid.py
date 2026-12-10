from collections import defaultdict, deque

import numpy as np


def parse_input(text: str) -> dict[str, set[str]]:
    """Turn a set of edge specifications into a graph."""
    graph = defaultdict(set)
    for line in text.splitlines():
        node, neighbors = line.split("-")
        # bidirectional, so add paths to both nodes to each other
        for n in neighbors.split(","):
            graph[node].add(n)
            graph[n].add(node)
    return graph


def find_corners(graph):
    """Return the corners, which are the only nodes with just 2 neighbors."""
    return {n for n, neighbors in graph.items() if len(neighbors) == 2}


def distances(graph, start):
    """Calculate the distances of all points from a given point `start`."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for n in graph[node]:
            if n not in dist:
                dist[n] = dist[node] + 1
                queue.append(n)
    return dist


def find_center(graph):
    """Find the center-most point of the graph."""
    corners = find_corners(graph)
    all_dists = [distances(graph, c) for c in corners]
    for n in graph:
        if len({d[n] for d in all_dists}) == 1:
            return n
    raise ValueError("Graph has no center")


def assign_coordinates(graph, a, b):
    """Place every node on a relative (row, col) grid.

    Given the position of two adjacent corners, we can place all the points
    in a relative grid. We pick an arbitrary corner `a` to be the origin, (0,
    0). `b` is an adjacent corner (sharing a side with `a`), so dist(a, b) is
    the grid's width.
    """
    dist_a = distances(graph, a)
    dist_b = distances(graph, b)
    width = dist_a[b]
    return {
        node: (
            (dist_a[node] + dist_b[node] - width) // 2,
            (dist_a[node] - dist_b[node] + width) // 2,
        )
        for node in graph
    }


def fit_mapping(coords, placements):
    """Turn relative coordinates into absolute ones.

    This means finding the offset (x0, y0) as well as the step factors
    (ax, bx, ay, by) so that we can place any arbitrary point. By solving for
    step factors, it doesn't matter which adjacent corners `coords` was built from, because the reference placements fix the orientation.
    """
    lights = list(placements)  # for example, {"1": (11, 20), ...}
    if len(lights) != 3:
        raise ValueError("Need exactly 3 placements to fit the mapping")
    # M = a matrix of relative positions of the reference points
    M = np.array([[1, *coords[n]] for n in lights])
    # these are the given absolute x's and y's for the reference points
    xs = np.array([placements[n][0] for n in lights])
    ys = np.array([placements[n][1] for n in lights])
    # this solves the linear algebra to determine the offsets
    # np.linalg.solve(M, xs) answers "which [x0, ax, bx] makes M @ [x0, ax, bx]
    # = xs?" (More than 3 needs np.linalg.lstsq(M, xs)[0] instead.)
    return (
        tuple(round(v) for v in np.linalg.solve(M, xs)),
        tuple(round(v) for v in np.linalg.solve(M, ys)),
    )


def place(coords, mapping, light):
    """Convert a light's relative coordinates to absolute."""
    r, c = coords[light]
    (x0, ax, bx), (y0, ay, by) = mapping
    return x0 + ax * r + bx * c, y0 + ay * r + by * c
