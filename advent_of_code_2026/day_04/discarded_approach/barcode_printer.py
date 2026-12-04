import sys
from itertools import product

if len(sys.argv) > 1:
    filename = sys.argv[1]
    with open(filename) as f:
        raw_input = f.read().splitlines()
else:
    raw_input = ["rgbrgbrgbr"]

COLORS = "roygbv"
barcode = raw_input


def min_instructions_to_print_barcode(barcode):
    length = len(barcode)
    instructions = length
    for i in range(1, length):
        section = barcode[0:i]
        repeated = (section * (length))[0:length]
        # print(f"i={i}, barcode={barcode}, section={section}, repeated={repeated}")
        if repeated == barcode:
            instructions = i
            break
    return instructions


def generate_candidates(barcode):
    colors_in_barcode = list(set(c for c in barcode if c != "?") or "r")
    slots = [colors_in_barcode if c == "?" else c for c in barcode]
    return ["".join(p) for p in product(*slots)]


def min_instructions(barcode):
    barcode = barcode.strip()
    barcodes = generate_candidates(barcode)
    # print(f"barcodes={barcodes}")
    assert barcodes, "barcode must contain at least one color"
    return min(min_instructions_to_print_barcode(b) for b in barcodes)


def min_sum_instructions(barcodes):
    return sum(min_instructions(b) for b in barcodes)


if __name__ == "__main__":
    print(f"Sum of min instructions: {min_sum_instructions(raw_input)}")
