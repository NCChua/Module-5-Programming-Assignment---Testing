import unittest


class TestSum(unittest.TestCase):

    def test_sum_list(self):
        self.assertEqual(sum([1, 2, 3]), 6, "Should be 6")

    def test_sum_tuple(self):
        self.assertEqual(sum((1, 2, 3)), 6, "Should be 6")


if __name__ == "__main__":
    unittest.main()

"""
Test Results:

The tests both ran successfully. One test checked the sum() function
using a list and the other used a tuple. In both cases, the result was
equal to 6, which matched the expected answer.

These reslts show that the code worked correctly for the tested values.
Due to the tests being passed, there were no errors and the function
produced the expected output.
"""