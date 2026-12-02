# Take filename as CLI arg
import sys

WAYPOINTS = "roygbv"

if len(sys.argv) > 1:
    filename = sys.argv[1]
    with open(filename) as f:
        program = f.read().rstrip("\n")
else:
    program = "roygbv"


def step_count(program):
    step_count = 0
    last = 0
    for waypoint in program:
        dist = WAYPOINTS.index(waypoint) - last
        if dist <= 0:
            dist += len(WAYPOINTS)
        step_count += dist
        last = WAYPOINTS.index(waypoint)
    return step_count


if __name__ == "__main__":
    print(step_count(program))
