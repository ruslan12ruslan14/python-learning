#Завдання 1
n1 = 0
while n1 < 20:
    n1 = n1 + 1
    print(n1)

#Завдання 2
n2 = 11
while n2 > 0:
    n2 = n2 - 1
    if n2 == 0:
        print("Старт")
    else:
        print(n2)

#Завдання 3
n3 = 0
while True:
    nam = int(input("Ведіть число"))
    if nam == 0:
        print(n3)
        break
    else:
        n3 = n3 + nam

#Завдання 4
import random
answer = random.randint(1, 10)
while True:
    player_try = int(input("Вгадай чило від 1 до 10"))
    if player_try == answer:
        print("ти вгадав молодець")
        break
    else:
        print("спробуй ще раз")

#1
#3
#5
#Кінець
