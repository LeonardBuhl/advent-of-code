""" AoC 2025 - Day 7 - Laboratories - Part 1 Module """
from pathlib import Path
from math import dist

FILE_PATH = Path(__file__).with_name("data.txt")

LIMIT = 1000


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

    # end inner functions

    n = len(data)

    pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            distance = dist(data[i], data[j])
            pairs.append((distance, i, j))

    pairs.sort(key=lambda x: x[0])

    parent = list(range(n))

    for _, u, v in pairs[:LIMIT]:
        union(u, v)

    circuit_sizes = {}
    for i in range(n):
        root = find(i)
        circuit_sizes[root] = circuit_sizes.get(root, 0) + 1

    # apparently sort is always ascending
    sorted_sizes = sorted(circuit_sizes.values(), reverse=True)

    result = 1
    for size in sorted_sizes[:3]:
        result *= size

    return result


def main():
    """ main """
    data = read_file_in()
    print(get_solution(format_data(data)))


if __name__ == "__main__":
    main()
