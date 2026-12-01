""" AoC 2025 - Day 7 - Laboratories - Part 1 Module """
from pathlib import Path

FILE_PATH = Path(__file__).with_name("data.txt")


def read_file_in() -> str:
    """ Read the input file"""
    with open(FILE_PATH, "r", encoding="UTF-8") as file:
        contents = file.read()
    return contents


def format_data(data: str) -> list[list[str]]:
    """ Format the input data into a 2D list """
    lines = data.splitlines()

    formatted_data = [list(line) for line in lines]
    return formatted_data


def get_solution(data) -> int:
    """ Get the solution for the challenge """

    result = 0

    rows = len(data)
    cols = len(data[0])

    start_col = data[0].index('S')

    active_beams = {start_col}

    for row in range(rows):

        next_beams = set()

        for col in active_beams:

            if not (0 <= col < cols):
                continue

            char = data[row][col]

            if char == '^':
                result += 1

                if col - 1 >= 0:
                    next_beams.add(col - 1)
                if col + 1 < cols:
                    next_beams.add(col + 1)

            else:
                next_beams.add(col)

        active_beams = next_beams

    return result


def main():
    """ main """
    data = read_file_in()
    print(get_solution(format_data(data)))


if __name__ == "__main__":
    main()
