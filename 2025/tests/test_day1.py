"""Test for day 1."""

from pyaoc.day1 import INPUT_DIR, solve


def test_day1():
    assert solve(input_dir=INPUT_DIR, file_name="day1_sample.txt") == 3
