from functools import reduce
import re
import sys
from itertools import product

puzzle_input: str = "[*6] [4] [oct] [7] [bksp] [*9] [1->9] [/2] [0->9]"

BUTTONS = puzzle_input.split(" ")

initial_output_string = "0"


def press_button(value: int, button: str):
    button = button.strip("[]")

    # append
    if match := re.match(r"^(\d)$", button):
        if value == 0:
            result = int(match.group(1))
        else:
            result = int(str(value) + match.group(1))

    # multiply
    elif match := re.match(r"^\*(\d)$", button):
        result = value * int(match.group(1))

    # divide
    elif match := re.match(r"^\/(\d)$", button):
        result = value // int(match.group(1))

    # replace
    elif match := re.match(r"^(\d)->(\d)$", button):
        replaced = str(value).replace(match.group(1), match.group(2))
        result = int(replaced)

    # octal
    elif re.match(r"^oct$", button):
        octal = str(oct(value)).lstrip("0o")
        if len(octal) > 0:
            result = int(octal)
        else:
            result = 0

    # backspace
    elif re.match(r"^bksp$", button):
        value_string = str(value)
        if len(value_string) > 1:
            result = int(str(value)[:-1])
        else:
            result = 0

    else:
        raise ValueError(f"Unsupported button {button}")

    # max 4 digits, further button presses have no effect
    if result > 9999:
        return value

    return result


def apply_button_sequence(buttons, initial) -> int:
    return reduce(press_button, buttons, int(initial))


def find_achievable_values_by_button_count(buttons, times, seed) -> set[int]:
    button_permutations = [list(c) for c in product(buttons, repeat=times)]
    return {apply_button_sequence(sq, seed) for sq in button_permutations}


def find_possible_values(buttons) -> set[int]:
    seen = {0}
    frontier = {0}

    while frontier:
        new_this_round: set[int] = set()
        for v in frontier:
            generated_values = find_achievable_values_by_button_count(buttons, 1, v)
            new_this_round |= generated_values - seen
            seen |= new_this_round
        frontier = new_this_round

    return seen


if __name__ == "__main__":
    part_1_values = find_achievable_values_by_button_count(BUTTONS, 3, 0)
    print(f"Part 1 answer: {sum(part_1_values)}")

    part_2_values = find_possible_values(BUTTONS)
    print(f"Part 2 answer: {sum(part_2_values)}")
