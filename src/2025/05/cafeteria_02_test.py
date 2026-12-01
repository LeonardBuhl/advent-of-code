""" Test for ... - Part 1 """
from cafeteria_02 import get_solution, format_data


DATA = """3-5
10-14
16-20
12-18

1
5
8
11
17
32
"""


def test_solution():
    """ test the solution with the provided example """
    ranges, ids = format_data(DATA)
    assert get_solution(ranges, ids) == 14
