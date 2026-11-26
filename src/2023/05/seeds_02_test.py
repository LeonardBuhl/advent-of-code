import pytest
from seeds_02 import Solution

dataset = """
"""

@pytest.fixture
def solution() -> Solution:
    return Solution()

def test_solution(solution: Solution):
    assert solution.find_solution(solution.parse(dataset)) == 2
