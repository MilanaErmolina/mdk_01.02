import unittest
from Calculator import Calculator

class TestCalculator(unittest.TestCase):
  def setUp(self):
    self.calculator = Calculator()
  def test_add(self):
    self.assertEqual(self.calculator.add(4,7), 11)
    with self.assertRaises(TypeError):
            self.calculator.add(None, 5)

  def test_subtract(self):
    self.assertEqual(self.calculator.subtract(10,5), 5)
    with self.assertRaises(TypeError):
            self.calculator.subtract(8, None)

  def test_multiply(self):
    self.assertEqual(self.calculator.multiply(3,7), 21)
    with self.assertRaises(TypeError):
            self.calculator.multiply(None, 2)

  def test_divide(self):
    self.assertEqual(self.calculator.divide(10,2), 5)
    with self.assertRaises(TypeError):
            self.calculator.divide(2, None)
    with self.assertRaises(ZeroDivisionError):
            self.calculator.divide(2, 0)

  def test_exponentiation(self):
    self.assertEqual(self.calculator.exponentiation(5, 3), 125)
    with self.assertRaises(TypeError):
            self.calculator.exponentiation(None, 2)

  def test_root(self):
    self.assertEqual(self.calculator.root(25), 5)
    with self.assertRaises(ValueError):
            self.calculator.root(-36)


  def test_module(self):
    self.assertEqual(self.calculator.module(-7), 7)
    with self.assertRaises(TypeError):
            self.calculator.module(None)
    
if __name__ == "__main__":
  unittest.main()


