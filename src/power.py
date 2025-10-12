from .constants import OperationType

def power_operation(base: OperationType, exponent: OperationType) -> OperationType:
    """Вычисляет возведение в степень"""
    return base ** exponent