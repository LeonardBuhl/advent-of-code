""" AoC 2025 - Day 5 - Cafeteria - Part 1 Module """
from pathlib import Path

FILE_PATH = Path(__file__).with_name("data.txt")


def read_file_in() -> str:
    """ Read the input file """
    with open(FILE_PATH, "r", encoding="UTF-8") as file:
        contents = file.read()
    return contents


def format_data(data: str):
    """ Format the input data into a 2D list """
    lines = data.splitlines()

    split = [i for i, line in enumerate(lines) if line.strip() == ""]

    ranges = lines[:split[0]]
    ranges = [s.split('-') for s in ranges]
    ranges = [(int(left), int(right)) for left, right in ranges]

    ids = lines[split[0] + 1:]
    ids = list(map(int, ids))

    return ranges, ids


def get_solution(ranges, ids) -> int:
    """ Get the solution for the challenge """
    result = 0

    for num in ids:
        for left, right in ranges:
            if left <= num <= right:
                result += 1
                break

    return result


def main():
    """ main """
    data = read_file_in()
    ranges, ids = format_data(data)
    print(get_solution(ranges, ids))


if __name__ == "__main__":
    main()
