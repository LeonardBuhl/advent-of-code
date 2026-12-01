""" AoC 2025 - Day 7 - Laboratories - Part 1 Module """
from pathlib import Path
from collections import defaultdict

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

    rows = len(data)
    cols = len(data[0])

    start_col = data[0].index('S')

    active_timelines = defaultdict(int)
    active_timelines[start_col] = 1

    for row in range(rows):

        next_timelines = defaultdict(int)

        for col, count in active_timelines.items():

            if not (0 <= col < cols):
                continue

            char = data[row][col]

            if char == '^':

                if col - 1 >= 0:
                    next_timelines[col - 1] += count
                if col + 1 < cols:
                    next_timelines[col + 1] += count

            else:
                next_timelines[col] += count

        active_timelines = next_timelines

    return sum(active_timelines.values())


def main():
    """ main """
    data = read_file_in()
    print(get_solution(format_data(data)))


if __name__ == "__main__":
    main()
