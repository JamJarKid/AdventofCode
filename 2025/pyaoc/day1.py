"""Day 1 Solution."""

import math
from pathlib import Path

INPUT_DIR = Path(".").parent / "inputs"


def parse_input(input_dir: Path, file_name: str) -> list[int]:
    """Function to parse text input."""
    rotations = []

    with open(input_dir / file_name) as f:
        for line in f.readlines():
            operator = -1 if line[0] == "L" else 1
            rotation_amount = int(line[1:])
            rotations.append(operator * rotation_amount)
    return rotations


def calculate_rotations(rotations: list[int]) -> int:
    """Calculate total amount of rotations of puzzle."""
    DIAL_MAX = 100
    DIAL_MIN = 0

    dial = 50
    zeroes = 0

    for move in rotations:
        if abs(move) > 100:
            move = move - 100 * math.floor(move / 100)

        dial += move

        if (dial == 0) | (dial == 100):
            zeroes += 1
            dial = 0

        if dial > DIAL_MAX:
            dial = dial - DIAL_MAX

        elif dial < DIAL_MIN:
            dial = dial + DIAL_MAX

    return zeroes


def calculate_0_passes(rotations: list[int]) -> int:
    DIAL_MAX = 100
    DIAL_MIN = 0

    dial = 50
    passes = 0

    for move in rotations:
        current_move = move
        if abs(current_move) >= DIAL_MAX:
            full_rotations = math.trunc(current_move / DIAL_MAX)
        else:
            full_rotations = 0

        passes += abs(full_rotations)
        current_move = current_move - full_rotations * DIAL_MAX

        before_dial = dial
        after_dial = before_dial + current_move

        if (before_dial == 0) | (before_dial == 100):
            can_increment = False
        else:
            can_increment = True

        if (after_dial == 0) | (after_dial == 100):
            dial = 0
            if can_increment:
                passes += 1

        elif after_dial > DIAL_MAX:
            dial = after_dial - DIAL_MAX
            if can_increment:
                passes += 1

        elif after_dial < DIAL_MIN:
            dial = after_dial + DIAL_MAX
            if can_increment:
                passes += 1
        else:
            dial = after_dial

    return passes


def solve_part1(input_dir: Path, file_name: str) -> int:
    """Solve day 1 puzzle."""
    rotations = parse_input(input_dir=input_dir, file_name=file_name)
    return calculate_rotations(rotations)


def solve_part2(input_dir: Path, file_name: str) -> int:
    """Solve day 2 puzzle."""
    rotations = parse_input(input_dir=input_dir, file_name=file_name)
    return calculate_0_passes(rotations)


if __name__ == "__main__":
    print("Part 1 Solution:")
    print(solve_part1(input_dir=INPUT_DIR, file_name="day1_part1_full.txt"))
    print("Part 2 Solution:")
    print(solve_part2(input_dir=INPUT_DIR, file_name="day1_part1_full.txt"))
