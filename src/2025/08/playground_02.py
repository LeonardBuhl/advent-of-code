""" AoC 2025 - Day 7 - Laboratories - Part 1 Module """
from pathlib import Path
from math import dist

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

    for line in lines:
        formatted_data.append(tuple(int(coord) for coord in line.split(',')))

    return formatted_data


def get_solution(data) -> int:
    """ Get the solution for the challenge """
    result = 0

    # inner functions

    def find(i):
        if parent[i] != i:
            parent[i] = find(parent[i])
        return parent[i]

    def union(i, j):
        root_i = find(i)
        root_j = find(j)
        if root_i != root_j:
            parent[root_i] = root_j
            return True
        return False

    # end inner functions

    n = len(data)

    pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            distance = dist(data[i], data[j])
            pairs.append((distance, i, j))

    pairs.sort(key=lambda x: x[0])

    parent = list(range(n))
    num_circuits = n

    for _, u, v in pairs:
        if union(u, v):
            num_circuits -= 1

            if num_circuits == 1:
                x1 = data[u][0]
                x2 = data[v][0]
                result = x1 * x2

    return result


def main():
    """ main """
    data = read_file_in()
    print(get_solution(format_data(data)))


if __name__ == "__main__":
    main()
