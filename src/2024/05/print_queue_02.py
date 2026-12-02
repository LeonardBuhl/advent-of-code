""" AoC 2024 - Day 5 - Print Queue - Part 2 Module """
from heapq import heapify, heappop, heappush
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


def _reorder(update: list[int], rules: list[tuple[int, int]]) -> list[int]:
    pages = set(update)
    following_pages = {page: set() for page in update}
    incoming_rules = {page: 0 for page in update}

    for before, after in rules:
        if before in pages and after in pages and after not in following_pages[before]:
            following_pages[before].add(after)
            incoming_rules[after] += 1

    original_positions = {page: index for index, page in enumerate(update)}
    ready = [(original_positions[page], page) for page in update
             if incoming_rules[page] == 0]
    heapify(ready)
    ordered = []

    while ready:
        _, page = heappop(ready)
        ordered.append(page)
        for following_page in following_pages[page]:
            incoming_rules[following_page] -= 1
            if incoming_rules[following_page] == 0:
                heappush(
                    ready, (original_positions[following_page], following_page))

    if len(ordered) != len(update):
        raise ValueError(
            "Page ordering rules contain a cycle for this update.")
    return ordered


def get_solution(data: tuple[list[tuple[int, int]], list[list[int]]]) -> int:
    """Sum the middle pages from corrected updates."""
    rules, updates = data
    return sum(_reorder(update, rules)[len(update) // 2] for update in updates
               if not _is_ordered(update, rules))


def main():
    """ main """
    data = read_file_in()
    print(get_solution(format_data(data)))


if __name__ == "__main__":
    main()
