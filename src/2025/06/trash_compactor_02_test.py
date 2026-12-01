""" Test for Printing Department - Part 2 """
from trash_compactor_02 import get_solution, format_data


# had to change the test data a bit so it would match the input data
DATA = \
    """123 328  51 64 
 45 64  387 23 
  6 98  215 314
               
*   +   *   +  
"""


def test_solution():
    """ test the solution with the provided example """
    assert get_solution(format_data(DATA)) == 3263827
