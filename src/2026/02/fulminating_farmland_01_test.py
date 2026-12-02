import pytest
from fulminating_farmland_01 import Solution


@pytest.fixture
def solution() -> Solution:
    return Solution()


@pytest.mark.parametrize("dataset, expected", [
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35),
])
def test_solution(solution: Solution, dataset: str, expected: int):
    assert solution.find_solution(solution.parse(dataset)) == expected
