import pytest
from calculator_Ivanov import add, subtract, multiply, divide, square_root, help_calculator

def test_add():
    assert add(3, 2) == 5, "Ошибка в функции сложения: 3 + 2 должно быть 5"
    assert add(-1, 1) == 0, "Ошибка в функции сложения: -1 + 1 должно быть 0"
    assert add(0, 0) == 0, "Ошибка в функции сложения: 0 + 0 должно быть 0"
    assert add(2.5, 3.5) == 6.0, "Ошибка в функции сложения: 2.5 + 3.5 должно быть 6.0"

def test_subtract():
    assert subtract(5, 2) == 3, "Ошибка в функции вычитания: 5 - 2 должно быть 3"
    assert subtract(2, 5) == -3, "Ошибка в функции вычитания: 2 - 5 должно быть -3"
    assert subtract(0, 0) == 0, "Ошибка в функции вычитания: 0 - 0 должно быть 0"
    assert subtract(10, -5) == 15, "Ошибка в функции вычитания: 10 - (-5) должно быть 15"

def test_multiply():
    assert multiply(3, 2) == 6, "Ошибка в функции умножения: 3 * 2 должно быть 6"
    assert multiply(-1, 5) == -5, "Ошибка в функции умножения: -1 * 5 должно быть -5"
    assert multiply(0, 10) == 0, "Ошибка в функции умножения: 0 * 10 должно быть 0"
    assert multiply(2.5, 2) == 5.0, "Ошибка в функции умножения: 2.5 * 2 должно быть 5.0"

def test_divide():
    assert divide(6, 2) == 3, "Ошибка в функции деления: 6 / 2 должно быть 3"
    assert divide(5, 2) == 2.5, "Ошибка в функции деления: 5 / 2 должно быть 2.5"
    assert divide(-10, 2) == -5, "Ошибка в функции деления: -10 / 2 должно быть -5"
    assert divide(5, 0) == "Ошибка: Деление на ноль!", "Неправильное сообщение при делении на ноль"

def test_square_root():
    assert square_root(9) == 3.0, "Ошибка в функции извлечения корня: корень из 9 должен быть 3.0"
    assert square_root(0) == 0.0, "Ошибка в функции извлечения корня: корень из 0 должен быть 0.0"
    assert square_root(2.25) == 1.5, "Ошибка в функции извлечения корня: корень из 2.25 должен быть 1.5"
    assert square_root(-4) == "Ошибка: Невозможно извлечь корень из отрицательного числа!", "Неправильное сообщение при извлечении корня из отрицательного числа"

def test_help_calculator():
    help_text = help_calculator()
    assert "Доступные операции:" in help_text
    assert "+ (сложение)" in help_text
    assert "- (вычитание)" in help_text
    assert "* (умножение)" in help_text
    assert "/ (деление)" in help_text
    assert "sqrt (извлечение квадратного корня)" in help_text
    assert "help (вывод справки)" in help_text
    assert "exit (выход из программы)" in help_text
