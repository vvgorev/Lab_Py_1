from typing import Union

OperationType = Union[float, int]

class CalculationError(Exception):
    """Базовое исключение для калькулятора"""
    pass