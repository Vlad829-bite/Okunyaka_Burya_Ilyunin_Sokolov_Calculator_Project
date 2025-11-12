import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Ошибка: Деление на ноль!"
    return a / b

def square_root(a):
    if a < 0:
        return "Ошибка: Невозможно извлечь корень из отрицательного числа!"
    return math.sqrt(a)

def help_calculator():
    return """
Доступные операции:
  + (сложение)
  - (вычитание)
  * (умножение)
  / (деление)
  sqrt (извлечение квадратного корня)
  help (вывод справки)
  exit (выход из программы)
"""

def run_calculator():
    print("Добро пожаловать в калькулятор!")
    while True:
        operation = input("Введите операцию (+, -, *, /, sqrt, help, exit): ").strip().lower()

        if operation == 'exit':
            print("До свидания!")
            break
        elif operation == 'help':
            print(help_calculator())
            continue
        elif operation == 'sqrt':
            try:
                num = float(input("Введите число для извлечения корня: "))
                result = square_root(num)
                print(f"Результат: {result}")
            except ValueError:
                print("Ошибка: Введено некорректное число.")
            continue
        elif operation in ['+', '-', '*', '/']:
            try:
                num1 = float(input("Введите первое число: "))
                num2 = float(input("Введите второе число: "))
                
                if operation == '+':
                    result = add(num1, num2)
                elif operation == '-':
                    result = subtract(num1, num2)
                elif operation == '*':
                    result = multiply(num1, num2)
                elif operation == '/':
                    result = divide(num1, num2)
                print(f"Результат: {result}")
            except ValueError:
                print("Ошибка: Введено некорректное число.")
            continue
        else:
            print("Неизвестная операция. Введите 'help' для списка доступных операций.")

if __name__ == "__main__":
    run_calculator()
