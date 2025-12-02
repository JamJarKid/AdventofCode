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
    print(rotations)
    return rotations


def calculate_rotations(rotations: list[int]) -> int:
    """Calculate total amount of rotations of puzzle."""
    DIAL_MAX = 100
    DIAL_MIN = 0

    dial = 50
    zeroes = 0

    for move in rotations:

        if abs(move) > 100:
            move = move - 100 * math.floor(move/100)

        dial += move

        if (dial == 0) | (dial == 100):
            zeroes += 1
            dial = 0

        if dial > DIAL_MAX:
            dial = dial - DIAL_MAX

        elif dial < DIAL_MIN:
            dial = dial + DIAL_MAX

    return zeroes


def solve(input_dir: Path, file_name: str) -> int:
    """Solve day 1 puzzle."""
    rotations = parse_input(input_dir=input_dir, file_name=file_name)
    return calculate_rotations(rotations)

if __name__ == "__main__":
    print(solve(input_dir=INPUT_DIR, file_name="day1_full.txt"))
