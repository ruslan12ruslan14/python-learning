import random
import math
import time
#Завдання 1
for i in range(1, 6):
    print(random.randint(1, 100))

#Завдання 2
game = ["GTA V", "Roblox", "terraria", "CS 2", "skyrim"]
print(random.choice(game))

#Завдання 3
try:
    n = float(input("Enter a number: "))
    print(math.sqrt(n))
except ValueError:
    pass

#Завдання 3
timer = 5
for i in range (1, 6):
    print(timer)
    time.sleep(1)
    timer -= 1
print("Старт")