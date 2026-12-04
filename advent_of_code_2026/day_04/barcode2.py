from collections import defaultdict
import sys


def read_lines(filename):
    """Part 1: one barcode per line."""
    with open(filename) as f:
        return f.read().splitlines()


def read_single(filename):
    """Part 2: the whole file is one barcode."""
    with open(filename) as f:
        return [f.read().replace("\n", "")]


READERS = {"lines": read_lines, "single": read_single}


def min_instructions_to_print_barcode(barcode):
    full_length = len(barcode)
    for i in range(1, full_length + 1):
        positions = defaultdict(set)
        for index, color in enumerate(barcode):
            if color != "?":
                positions[index % i].add(color)
        if all(len(colors) < 2 for colors in positions.values()):
            return i
    return full_length


def min_sum_instructions(barcodes):
    return sum(min_instructions_to_print_barcode(b) for b in barcodes)


def main(argv):
    if len(argv) > 2:
        algorithm, filename = str(argv[1]), str(argv[2])
        if algorithm not in READERS:
            raise ValueError(f"Unknown read algorithm: {algorithm}")
        barcodes: list[str] = READERS[algorithm](filename)
    else:
        barcodes = ["??bg?v??"]

    print(f"Sum of min instructions: {min_sum_instructions(barcodes)}")


if __name__ == "__main__":
    main(sys.argv)
