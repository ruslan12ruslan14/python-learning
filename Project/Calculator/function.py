import json
import math

history = []

try:

    with open('history.json', 'r') as file:
        history = json.load(file)

except FileNotFoundError:

    with open('history.json', 'w') as file:
        json.dump(history, file)

def show_menu():

    print("=== CALCULATOR ===\n"
          "1. Додавання\n"
          "2. Віднімання\n"
          "3. Множення\n"
          "4. Ділення\n"
          "5. Піднесення до квадрату\n"
          "6. Корінь з числа\n"
          "7. Історія обчислень\n"
          "8. Очистити історію\n"
          "9. Вихід")
def save():

    with open('history.json', 'w') as f:
        json.dump(history, f)

def menu(command1):

    if command1 == 1:

        try:
            n11 = float(input("Перше число: "))
            n12 = float(input("Друге число: "))
            print(add(n11, n12))
            n1 = f"{n11} + {n12} = {n11 + n12}"
            history.append(n1)

        except ValueError:
            print("Неправильне число!!!")

    elif command1 == 2:

        try:
            n21 = float(input("Перше число: "))
            n22 = float(input("Друге число: "))
            print(sub(n21, n22))
            n2 = f"{n21} - {n22} = {n21 - n22}"
            history.append(n2)

        except ValueError:
            print("Неправильне число!!!")

    elif command1 == 3:

        try:
            n31 = float(input("Перше число: "))
            n32 = float(input("Друге число: "))
            print(mul(n31, n32))
            n3 = f"{n31} * {n32} = {n31 * n32}"
            history.append(n3)

        except ValueError:
            print("Неправильне число!!!")

    elif command1 == 4:

        try:
            n41 = float(input("Перше число: "))
            n42 = float(input("Друге число: "))
            print(div(n41, n42))
            n4 = f"{n41} / {n42} = {n41 / n42}"
            history.append(n4)

        except ValueError:
            print("Неправильне число!!!")

        except ZeroDivisionError:
            print("На нуль ділити не можна!!!")

    elif command1 == 5:

        try:
            n51 = float(input("Перше число: "))
            n52 = float(input("Друге число: "))
            print(pow(n51, n52))
            n5 = f"{n51} у степені {n52} = {math.pow(n51, n52)}"
            history.append(n5)

        except ValueError:
            print("Неправильне число!!!")

    elif command1 == 6:

        try:
            n61 = float(input("Корінь з числа: "))
            print(sqrt(n61))
            n6 = f"Корінь з числа {n61}  = {math.sqrt(n61)}"
            history.append(n6)

        except ValueError:
            print("Неправильне число!!!")

    elif command1 == 7:

        if len(history) == 0:
            print("Пусто")
        else:
            for value,i in enumerate(history):
                print(f"{value + 1}: {i}")
    elif command1 == 8:

        history.clear()
        print("Історію очищено")
    save()

def add(n1, n2):
    return n1 + n2

def sub(n1, n2):
    return n1 - n2

def mul(n1, n2):
    return n1 * n2

def div(n1, n2):
    return n1 / n2

def pow(n1, n2):
    return math.pow(n1, n2)

def sqrt(n):
    return math.sqrt(n)
