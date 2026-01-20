import unittest
from calculator import Calculator

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add(self):
        self.assertEqual(self.calculator.add(2, 3), 5)
        self.assertEqual(self.calculator.add(-2, 3), 1)
        self.assertEqual(self.calculator.add(-2, -3), -5)

    def test_subtract(self):
        self.assertEqual(self.calculator.subtract(2, 3), -1)
        self.assertEqual(self.calculator.subtract(-2, 3), -5)
        self.assertEqual(self.calculator.subtract(-2, -3), 1)

    def test_multiply(self):
        self.assertEqual(self.calculator.multiply(2, 3), 6)
        self.assertEqual(self.calculator.multiply(-2, 3), -6)
        self.assertEqual(self.calculator.multiply(-2, -3), 6)

    def test_divide(self):
        self.assertEqual(self.calculator.divide(2, 3), 2/3)
        self.assertEqual(self.calculator.divide(-2, 3), -2/3)
        self.assertRaises(ZeroDivisionError, self.calculator.divide, 2, 0)

    def test_percentage(self):
        self.assertEqual(self.calculator.percentage(2, 3), (2/3)*100)
        self.assertEqual(self.calculator.percentage(-2, 3), (-2/3)*100)
        self.assertEqual(self.calculator.percentage(-2, -3), (2/3)*100)

    def test_power(self):
        self.assertEqual(self.calculator.power(2, 3), 2**3)
        self.assertEqual(self.calculator.power(-2, 3), -2**3)
        self.assertEqual(self.calculator.power(-2, -3), 1/(-2**3))

    def test_square_root(self):
        self.assertEqual(self.calculator.square_root(4), 2)
        self.assertRaises(ValueError, self.calculator.square_root, -4)

    def test_modulus(self):
        self.assertEqual(self.calculator.modulus(17, 5), 2)
        self.assertEqual(self.calculator.modulus(-17, 5), 3)
        self.assertEqual(self.calculator.modulus(17, -5), 2)

    def test_evaluate_expression(self):
        self.assertEqual(self.calculator.evaluate_expression("1+2*3"), 7)
        self.assertEqual(self.calculator.evaluate_expression("1+2+3"), 6)
        self.assertEqual(self.calculator.evaluate_expression("1-2*3"), -5)
        self.assertEqual(self.calculator.evaluate_expression("10/2"), 5)

    def test_calculate(self):
        self.assertEqual(self.calculator.calculate("1+2"), 3)
        self.assertEqual(len(self.calculator.get_history()), 1)

    def test_get_history(self):
        self.calculator.calculate("1+2")
        self.calculator.calculate("3*4")
        self.assertEqual(len(self.calculator.get_history()), 2)

    def test_clear_input(self):
        self.calculator.clear_input()
        self.assertEqual(self.calculator.current_input, "")

    def test_reset(self):
        self.calculator.calculate("1+2")
        self.calculator.reset()
        self.assertEqual(len(self.calculator.get_history()), 0)
        self.assertEqual(self.calculator.current_input, "")

    def test_undo(self):
        self.calculator.calculate("1+2")
        self.calculator.calculate("3*4")
        self.calculator.undo()
        self.assertEqual(len(self.calculator.get_history()), 1)

if __name__ == "__main__":
    unittest.main()