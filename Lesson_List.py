#Завдання 1
game = ["GTA V", "Roblox", "terraria", "CS 2", "skyrim"]
for i in game:
    print(i)

#Завдання 2
num = []
n = 0
for i in range(1,6):
    num_add = int(input(f"Ведіть число номер {i}: "))
    num.append(num_add)
    n += num[i-1]
print(n)

#Завдання 3
names = ["Руслан","Іван","Олександр"]
print(names)
names.append("Софія")
names.remove("Олександр")
print(names)

#Завдання 4
num1 = []
for i in range(1,6):
    num_add = int(input(f"Ведіть число номер {i}: "))
    num1.append(num_add)
print("Мінімум:",min(num1),"Максимум:",max(num1))

#Завдання 5
games = ["GTA V", "Roblox", "terraria", "CS 2", "skyrim"]
user_answer = str(input())
search1 = False
for i in games:
    if i == user_answer:
        print("Гра знайдена")
        search1 = True
        break
if search1 == False:
    print("гра не знайдена")
