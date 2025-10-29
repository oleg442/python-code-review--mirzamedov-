def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Ошибка: деление на ноль!"
    return a / b

def main():
    print("Простой калькулятор")
    print("1 - сложение")
    print("2 - вычитание")
    print("3 - умножение")
    print("4 - деление")

    choice = input("Выберите операцию (1-4): ")
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))

    if choice == '1':
        print("Результат:", add(a, b))
    elif choice == '2':
        print("Результат:", subtract(a, b))
    elif choice == '3':
        print("Результат:", multiply(a, b))
    elif choice == '4':
        print("Результат:", divide(a, b))
    else:
        print("Неверный выбор!")

if name == "main":
    main()
