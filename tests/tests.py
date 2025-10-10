import unittest
import sys
import os

# Добавляем путь к src для импорта
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.calc import process_rpn_string, CalculationError


class TestRPNCalculator(unittest.TestCase):
    
    def test_basic_operations(self):
        self.assertEqual(process_rpn_string("3 4 +"), 7)
        self.assertEqual(process_rpn_string("5 3 -"), 2)
        self.assertEqual(process_rpn_string("2 3 *"), 6)
        self.assertEqual(process_rpn_string("10 2 /"), 5)
    
    def test_complex_expression(self):
        self.assertEqual(process_rpn_string("5 1 2 + 4 * + 3 -"), 14)
    
    def test_power_operation(self):
        self.assertEqual(process_rpn_string("2 3 **"), 8)
        self.assertEqual(process_rpn_string("4 2 **"), 16)
    
    def test_integer_division(self):
        self.assertEqual(process_rpn_string("7 2 //"), 3)
        self.assertEqual(process_rpn_string("8 3 %"), 2)
    
    def test_error_cases(self):
        with self.assertRaises(CalculationError):
            process_rpn_string("3 4 + *")  # Недостаточно операндов
        
        with self.assertRaises(CalculationError):
            process_rpn_string("10 0 /")  # Деление на ноль
        
        with self.assertRaises(CalculationError):
            process_rpn_string("abc 2 +")  # Нечисловой токен


if __name__ == '__main__':
    unittest.main()