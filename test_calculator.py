# https://github.com/AmxriMcNab/Lab-11---A.M--.git
# Partner 1: Amari McNab
# Partner 2: Amari McNab
#a
import unittest
from calculator import add, subtract, mul, div, logarithm, exp, square_root, hypotenuse

class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)

    def test_multiply(self):
        self.assertEqual(mul(3, 4), 12)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            div(5, 0)

    def test_divide(self):
        self.assertAlmostEqual(div(2, 0.5), 4)

    def test_logarithm(self):
        self.assertAlmostEqual(logarithm(2, 8), 3.0)

    def test_log_invalid_argument(self):
        with self.assertRaises(ValueError):
            logarithm(1, 10)
        with self.assertRaises(ValueError):
            logarithm(2, -5)

    def test_hypotenuse(self):
        self.assertAlmostEqual(hypotenuse(3, 4), 5.0)

    def test_sqrt(self):
        self.assertAlmostEqual(square_root(16), 4.0)
        with self.assertRaises(ValueError):
            square_root(-9)

if __name__ == '__main__':
    unittest.main()
