import pytest
from fulminating_farmland_02 import Solution


@pytest.fixture
def solution() -> Solution:
    return Solution()


@pytest.mark.parametrize("dataset, expected", [
    ("vrvbvg", 33),
    ("groovyyoyo", 55),
    ("roygbvroygbvroygbv", 103),
])
def test_solution(solution: Solution, dataset: str, expected: int):
    assert solution.find_solution(solution.parse(dataset)) == expected
