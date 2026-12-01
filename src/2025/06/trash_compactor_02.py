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

    formatted_data = []

    matrix = [list(line) for line in lines]

    max_index_vert = len(matrix) - 1  # ⬇️
    max_index_hor = len(matrix[0]) - 1  # ➡️

    i = 0  # ⬇️
    j = 0  # ➡️

    # so much hardcoded stuff today
    individual_problem = [matrix[4][0]]

    while j <= max_index_hor:

        num = ""
        i = 0

        # found a seperator between two problems, append the previous problem and continue
        if matrix[0][j] == matrix[1][j] == matrix[2][j] == matrix[3][j] == " ":
            formatted_data.append(individual_problem)
            individual_problem = [matrix[4][j+1]]
            j += 1
            continue

        while i <= max_index_vert:

            if i == max_index_vert:
                individual_problem.append(int(num))
                num = ""
                break

            elem = matrix[i][j]
            num = num + elem

            i += 1

        if j == max_index_hor:
            formatted_data.append(individual_problem)

        j += 1

    return formatted_data


def get_solution(data) -> int:
    """ Get the solution for the challenge """
    result = 0

    for problem in data:
        if '*' in problem:
            nums = problem[1:]
            result += prod(nums)

        if '+' in problem:
            nums = problem[1:]
            result += sum(nums)

    return result


def main():
    """ main """
    data = read_file_in()
    print(get_solution(format_data(data)))


if __name__ == "__main__":
    main()
