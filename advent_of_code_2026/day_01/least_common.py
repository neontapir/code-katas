import math
import sys
from collections import Counter

# Take filename as CLI arg
if len(sys.argv) < 2:
    print(f"Usage: {sys.argv[0]} <input_file>")
    sys.exit(1)

filename = sys.argv[1]

# Read and count in one pass
with open(filename) as f:
    counter = Counter(line.rstrip("\n") for line in f)

# Get top 3
bottom_n = counter.most_common()[-3:]
print(bottom_n)

# Multiply top 3 values
result = math.prod(int(item[0]) for item in bottom_n)
print(result)
