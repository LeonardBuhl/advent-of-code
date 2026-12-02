""" Test for Movie Theater - Part 1 """
from movie_theater_01 import get_solution, format_data


DATA = \
    """7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3
"""


def test_solution():
    """ test the solution with the provided example """
    assert get_solution(format_data(DATA)) == 50
