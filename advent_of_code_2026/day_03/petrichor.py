import sys

if len(sys.argv) > 1:
    filename = sys.argv[1]
    with open(filename) as f:
        raw_input = f.read().rstrip("\n")
else:
    raw_input = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""


def to_map(map):
    return [list(line) for line in map.splitlines()]


# Note that you have to access the map as map[y][x] because
# the first index is the row (y) and the second index is the column (x)
map = to_map(raw_input)


def detect_trees(map):
    trees = []
    for y, row in enumerate(map):
        for x, cell in enumerate(row):
            if cell == "#":
                trees.append((x, y))
    return trees


# print(f"Trees: {detect_trees(map)}")


def find_squares(map):
    trees = set(detect_trees(map))
    squares = 0
    for x, y in trees:
        # it's okay that this produces coordinates that are off the map,
        # those values aren't in trees anyway
        for i in range(1, min(len(map[0]), len(map))):
            if {(x + i, y), (x, y + i), (x + i, y + i)} <= trees:
                squares += 1
    return squares


squares = find_squares(map)
print(f"{squares=}")


# boxes also include rotated squares
# for example, the following has 5 squares, but 6 boxes due to the rotated
# square in the middle:
#
# #..#..#
# .......
# .......
# #..#..#
# .......
# .......
# #..#..#
#
# to do that, we need to vary dx and dy independently. notes that
# the squares logic is a special case where dy = 0.
# adding in dy...
def find_boxes_slow(map):
    trees = set(detect_trees(map))
    boxes = 0
    for x, y in trees:
        for dx in range(1, len(map[0])):
            for dy in range(len(map)):
                if {
                    (x + dx, y + dy),
                    (x - dy, y + dx),
                    (x + dx - dy, y + dx + dy),
                } <= trees:
                    boxes += 1
    return boxes


# But find_boxes_slow makes about trees × width × height checks.
# We can do better by only checking pairs of trees, which is O(trees^2).
def find_boxes(map):
    trees = set(detect_trees(map))
    boxes = 0
    for x, y in trees:
        for x2, y2 in trees:
            dx, dy = x2 - x, y2 - y
            if dx > 0 and dy >= 0 and {(x - dy, y + dx), (x2 - dy, y2 + dx)} <= trees:
                boxes += 1
    return boxes


boxes = find_boxes(map)
print(f"{boxes=}")
