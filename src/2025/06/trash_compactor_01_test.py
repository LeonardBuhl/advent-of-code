""" Test for Printing Department - Part 1 """
from trash_compactor_01 import get_solution, format_data


DATA = \
    """123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +  
"""


def test_solution():
    """ test the solution with the provided example """
    assert get_solution(format_data(DATA)) == 4277556
