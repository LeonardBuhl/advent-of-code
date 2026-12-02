""" AoC 2024 - Day 5 - Print Queue - Part 1 Module """
from pathlib import Path

FILE_PATH = Path(__file__).with_name("data.txt")


def read_file_in() -> str:
    """ Read the input file """
    with open(FILE_PATH, "r", encoding="UTF-8") as file:
        return file.read()


def format_data(data: str) -> tuple[list[tuple[int, int]], list[list[int]]]:
    """ Parse page ordering rules and page updates. """
    rules_data, updates_data = data.strip().split("\n\n", maxsplit=1)
    rules = [(int(before), int(after))
             for before, after in (line.split("|") for line in rules_data.splitlines())]
    updates = [list(map(int, line.split(",")))
               for line in updates_data.splitlines()]
    return rules, updates


def _is_ordered(update: list[int], rules: list[tuple[int, int]]) -> bool:
    positions = {page: index for index, page in enumerate(update)}
    return all(first not in positions or second not in positions
               or positions[first] < positions[second]
               for first, second in rules)


def get_solution(data: tuple[list[tuple[int, int]], list[list[int]]]) -> int:
    """Sum the middle pages from correctly ordered updates."""
    rules, updates = data
    return sum(update[len(update) // 2] for update in updates
               if _is_ordered(update, rules))


def main():
    """ main """
    data = read_file_in()
    print(get_solution(format_data(data)))


if __name__ == "__main__":
    main()
