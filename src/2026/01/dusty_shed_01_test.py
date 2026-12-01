import pytest
from dusty_shed_01 import Solution

dataset = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


@pytest.fixture
def solution() -> Solution:
    return Solution()


def test_solution(solution: Solution):
    assert solution.find_solution(solution.parse(dataset)) == 186276
