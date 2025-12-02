from pathlib import Path 

INPUT_DIR = Path(".").parent / inputs

def parse_input(input_dir: str, file_name:str) -> list[int]:
    rotations = []

    with open(input_dir / file_name) as f:
        for line in f.readlines():




def solve() -> int:
    return 0

