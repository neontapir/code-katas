# Take filename as CLI arg
import sys
from collections import Counter
from step_count import step_count

if len(sys.argv) > 1:
    filename = sys.argv[1]
    with open(filename) as f:
        program = f.read().rstrip("\n")
else:
    program = "roygbvroygbvroygbv"

max_steps_order = "rvbgyo"

counter = Counter(program)
print(counter)
max_path = ""
for c in max_steps_order:
    max_path += c * counter[c]
# print(max_path)
print(step_count(max_path))
