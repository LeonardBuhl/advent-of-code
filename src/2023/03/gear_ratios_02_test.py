import pytest
from gear_ratios_02 import Solution

dataset = [
    ["467..114.."],
    ["...*......"],
    ["..35..633."],
    ["......#..."],
    ["617*......"],
    [".....+.58."],
    ["..592....."],
    ["......755."],
    ["...$.*...."],
    [".664.598.."],
]

@pytest.fixture
def solution() -> Solution:
    return Solution()

def prepare_data(dataset: list[list[str]]) -> list[list[str]]:
        structured_data = []

        for outer_list in dataset:
            for inner_list in outer_list:
                structured_data.append(list(inner_list))

        return structured_data

def test_solution(solution: Solution):
    assert solution.find_symbols(prepare_data(dataset)) == 467835
