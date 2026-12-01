""" AoC 2025 - Day 5 - Cafeteria - Part 2 Module """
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
    sorted_ranges = sorted(ranges, key=lambda x: x[0])

    ids = lines[split[0] + 1:]
    ids = list(map(int, ids))

    return sorted_ranges, ids


# Note to self: WTF Bro
# The first range is 6.234.204.690.001 so 6 Trillion
# Fuck MemoryErrors :(


def get_solution(ranges, _) -> int:
    """ Get the solution for the challenge """
    merged = []

    start, end = ranges[0]

    for i in range(1, len(ranges)):
        next_start, next_end = ranges[i]

        if next_start <= end + 1:
            end = max(end, next_end)
        else:
            merged.append((start, end))
            start, end = next_start, next_end

    # Append the last range
    merged.append((start, end))

    # Calculate total count
    result = 0
    for start, end in merged:
        result += (end - start + 1)

    return result


def main():
    """ main """
    data = read_file_in()
    ranges, ids = format_data(data)
    print(get_solution(ranges, ids))


if __name__ == "__main__":
    main()
