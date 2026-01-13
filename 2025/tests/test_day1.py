"""Test for day 1."""

from pyaoc.day1 import INPUT_DIR, solve_part1, solve_part2


def test_day1_part1():
    assert solve_part1(input_dir=INPUT_DIR, file_name="day1_part1_sample.txt") == 3


def test_day1_part2():
    assert solve_part2(input_dir=INPUT_DIR, file_name="day1_part1_sample.txt") == 6
