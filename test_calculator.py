import unittest
from calculator import *
import math

class TestCalculator(unittest.TestCase):

    ######## Partner 1
    def test_multiply(self): # 3 assertions
        self.assertEqual(mul(2, 3), 6)
        self.assertEqual(mul(-2, 3), -6)
        self.assertEqual(mul(0, 10), 0)

    def test_divide(self): # 3 assertions
        self.assertEqual(div(2, 4), 2)
        self.assertEqual(div(-3, 6), -2)
        self.assertAlmostEqual(div(2, 0.5), 4)

    ######## Partner 2
    # they fill theirs

    ######## Partner 1
    def test_log_invalid_argument(self): # 1 assertion
        with self.assertRaises(ValueError):
            log(-10, 10)

    def test_hypotenuse(self): # 3 assertions
        self.assertAlmostEqual(hypotenuse(3, 4), 5)
        self.assertAlmostEqual(hypotenuse(5, 12), 13)
        self.assertAlmostEqual(hypotenuse(8, 15), 17)

    def test_sqrt(self): # 3 assertions
        with self.assertRaises(ValueError):
            square_root(-4)
        self.assertAlmostEqual(square_root(9), 3)
        self.assertAlmostEqual(square_root(0), 0)

if __name__ == "__main__":
    unittest.main()