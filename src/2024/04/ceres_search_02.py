""" AoC 2024 - Day 4 - Ceres Search - Part 2 Module """
from pathlib import Path
from typing import List

FILE_PATH = Path(__file__).with_name("data.txt")


def read_file_in() -> str:
    """ Read raw movement instructions from the local data file. """
    with open(FILE_PATH, "r", encoding="UTF-8") as file:
        contents = file.read()
    return contents


def format_data(data: str) -> List[List[str]]:
    """ Format the input data into a 2D list """
    lines = data.splitlines()
    formatted_data = [list(line) for line in lines]
    return formatted_data


def get_solution(data: List[List[str]]) -> int:
    """ Get the solution for the challenge """
    if not data or not data[0]:
        return 0

    result = 0
    max_x = len(data[0])  # cols
    max_y = len(data)  # rows

    for row_index in range(1, max_y - 1):
        for column_index in range(1, max_x - 1):
            if data[row_index][column_index] != "A":
                continue

            diagonal_one = {
                data[row_index - 1][column_index - 1],
                data[row_index + 1][column_index + 1],
            }
            diagonal_two = {
                data[row_index - 1][column_index + 1],
                data[row_index + 1][column_index - 1],
            }
            if diagonal_one == {"M", "S"} and diagonal_two == {"M", "S"}:
                result += 1

    return result


def main():
    """ main """
    data = read_file_in()
    print(get_solution(format_data(data)))


if __name__ == "__main__":
    main()
