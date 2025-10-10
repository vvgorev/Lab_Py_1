#!/usr/bin/env python3
"""
Основной файл для запуска RPN калькулятора
"""

import sys
import os

try:
    from .calc import process_rpn_string, CalculationError
except ImportError:
    # Для случая прямого запуска из папки src
    from calc import process_rpn_string, CalculationError


def main():
    if len(sys.argv) > 1:
        # Режим с аргументами командной строки
        expression = " ".join(sys.argv[1:])
        try:
            result = process_rpn_string(expression)
            print(result)
        except CalculationError as e:
            print(f"Ошибка: {e}")
            sys.exit(1)
    else:
        # Интерактивный режим
        print("RPN калькулятор. Для выхода введите 'exit'")
        while True:
            try:
                user_input = input("> ").strip()
                if user_input.lower() in ['exit', 'quit', 'выход']:
                    break
                if not user_input:
                    continue
                result = process_rpn_string(user_input)
                print(f"Результат: {result}")
            except CalculationError as e:
                print(f"Ошибка: {e}")
            except (KeyboardInterrupt, EOFError):
                print("\nЗавершение работы")
                break
            except Exception as e:
                print(f"Неожиданная ошибка: {e}")


if __name__ == "__main__":
    main()