from typing import List, Union
from .constants import OperationType, CalculationError
from .power import power_operation

def convert_to_number(value_str: str) -> OperationType:
    '''Преобразует строку в число (int или float)'''
    try:
        return int(value_str)
    except ValueError:
        try:
            return float(value_str)
        except ValueError:
            raise CalculationError(f'Некорректный элемент(не число): {value_str!r}')

def check_is_integer(value: OperationType) -> bool:
    '''Проверяет является ли число целым'''
    return isinstance(value, int)

def perform_operation(operator: str, left: OperationType, right: OperationType) -> OperationType:
    '''Выполняет математическую операцию'''
    if operator == '+':
        return left + right
    if operator == '-':
        return left - right
    if operator == '*':
        return left * right
    if operator == '/':
        if right == 0:
            raise CalculationError('Деление на ноль невозможно')
        return left / right
    if operator == '//':
        if not (check_is_integer(left) and check_is_integer(right)):
            raise CalculationError('Операция // требует целочисленные аргументы')
        if right == 0:
            raise CalculationError('Деление на ноль невозможно')
        return left // right
    if operator == '%':
        if not (check_is_integer(left) and check_is_integer(right)):
            raise CalculationError('Операция % требует целочисленные аргументы')
        if right == 0:
            raise CalculationError('Деление на ноль невозможно')
        return left % right
    if operator == '**':
        return power_operation(left, right)
    raise CalculationError(f'Неподдерживаемая операция: {operator!r}')

def split_expression(input_str: str) -> List[str]:
    '''Разделяет строку на элементы по пробелам'''
    elements = []
    for element in input_str.strip().split():
        element = element.strip('()')
        if element:
            elements.append(element)
    return elements

def evaluate_rpn(elements: List[str]) -> OperationType:
    '''Вычисляет значение выражения в RPN формате'''
    stack: List[OperationType] = []

    for idx, element in enumerate(elements, start=1):
        if element in {'+', '-', '*', '/', '//', '%', '**'}:
            if len(stack) < 2:
                raise CalculationError(f'Недостаточно данных для операции {element!r} элемент {idx}')
            right_operand = stack.pop()
            left_operand = stack.pop()
            result = perform_operation(element, left_operand, right_operand)
            stack.append(result)
        else:
            number_value = convert_to_number(element)
            stack.append(number_value)
    
    if len(stack) == 0:
        raise CalculationError('Пустое выражение')
    if len(stack) > 1:
        raise CalculationError('В выражении остались неиспользованные значения - ошибка в формате')
    return stack[0]

def process_rpn_string(input_string: str) -> OperationType:
    '''Вычисление RPN выражения из строки'''
    elements = split_expression(input_string)
    return evaluate_rpn(elements)