# calculator.py — intentionally problematic version

def ADD(a,b):  # 1) нарушение PEP8: имя функции в верхнем регистре и пробелы
    return a + b

def subtract(a, b):
    # 2) логическая ошибка: должно быть a - b, но возвращаем a + b
    return a + b

def multiply(a, b):
    # 3) избыточный код: лишняя переменная (не критично, но плохой стиль)
    c = a * b
    return c

def divide(a, b):
    # 4) потенциальная ошибка: нет проверки деления на ноль
    return a / b

# 5) неочевидная переменная, непонятное использование
r = 0

def main():
    print("Простой калькулятор (problematic version)")
    print("1 - сложение")
    print("2 - вычитание")
    print("3 - умножение")
    print("4 - деление")

    # 6) отсутствие обработки ошибок ввода; используем int() — упадёт на float или нечисле
    choice = input("Выберите операцию (1-4): ")
    a = int(input("Введите первое число: "))
    b = int(input("Введите второе число: "))

    if choice == '1':
        result = ADD(a, b)
    elif choice == '2':
        result = subtract(a, b)
    elif choice == '3':
        result = multiply(a, b)
    elif choice == '4':
        result = divide(a, b)
    else:
        print("Неверный выбор!")
        return

    # 7) магическое число без объяснения
    if result > 100:
        print("Результат слишком большой!")

    print("Результат:", result)

if name == "main":
    main()
