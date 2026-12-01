""" AoC 2025 - Day 4 - Printing Department - Part 1 Module """
from pathlib import Path
from math import prod

FILE_PATH = Path(__file__).with_name("data.txt")


def read_file_in() -> str:
    """ Read the input file"""
    with open(FILE_PATH, "r", encoding="UTF-8") as file:
        contents = file.read()
    return contents


def format_data(data: str) -> list[list[str]]:
    """ Format the input data into a 2D list """
    lines = data.splitlines()

    formatted_data = [
        [(int(cell) if cell.isdigit() else cell) for cell in line.split()]
        for line in lines
    ]

    formatted_data = [list(col) for col in zip(*formatted_data)]
    return formatted_data


def get_solution(data) -> int:
    """ Get the solution for the challenge """

    result = 0

    for problem in data:
        if '*' in problem:
            nums = problem[:-1]
            result += prod(nums)

        if '+' in problem:
            nums = problem[:-1]
            result += sum(nums)

    return result


def main():
    """ main """
    data = read_file_in()
    print(get_solution(format_data(data)))


if __name__ == "__main__":
    main()
