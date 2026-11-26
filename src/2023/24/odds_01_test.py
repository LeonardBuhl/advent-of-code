import pytest
from odds_01 import Solution

dataset = """
19, 13, 30 @ -2,  1, -2
18, 19, 22 @ -1, -1, -2
20, 25, 34 @ -2, -2, -4
12, 31, 28 @ -1, -2, -1
20, 19, 15 @  1, -5, -3
"""

@pytest.fixture
def solution() -> Solution:
    return Solution()

def test_solution(solution: Solution):
    data = solution.parse(dataset.strip().splitlines())
    assert solution.find_solution(data, 7, 27) == 2
