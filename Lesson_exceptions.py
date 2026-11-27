#Завдання 1
try:
    n = int(input("Введіть число"))
except ValueError:
    print("Ви ввели щось не правильно")
else:
    print(n)

#Завдання 2
try:
    n1 = float(input("Введіть перше число: "))
    n2 = float(input("Введіть друге число: "))
    print(n1 / n2)
except ZeroDivisionError:
    print("На нуль ділити не можна")
except ValueError:
    print("Ви ввели щось не так")

#Завдання 3
import random
answer = random.randint(1, 10)
while True:
    try:
        player_try = str(input("Вгадай чило від 1 до 10: "))
        if int(player_try) > answer:
            print("Загадане число меньше")
        elif int(player_try) < answer:
            print("Загадане число більше")
        elif int(player_try) == answer:
            print(f"Ти вгадав число {answer} це саме те що я загадав")
            break
        elif int(player_try) > 10:
            print("Число завелике")
        elif int(player_try) < 1:
            print("Число замале")
        else:
            print("Спробуй ще раз")
    except ValueError:
        print(str(player_try), "це не число")

#Завдання 4
game = ["GTA V", "Roblox", "terraria", "CS 2", "skyrim"]
while True:
    try:
        user_command = str(input()).lower().strip()
        if user_command == "exit":
            break
        print(game[int(user_command)])
    except ValueError:
        print("Ви ввели не число")
    except IndexError:
        print("Інедекс не знайдений")

try:
    user_n = int(input())
except ValueError:
    print("це не число")
else:
    print(user_n)
finally:
    print("кінець")