#Завдання 1
name = str(input("Введіть ім'я:"))
print(name.lower())
print(name.upper())

#Завдання 2
str1 = str(input(""))
print(str1.strip())

#Завдання 3
str2 = str(input().lower())
print(str2.replace("погано","Добре"))

#Завдання 4
str3 = str(input(""))
print(str3[0])
print(str3[len(str3)- 1])
print(str3[:3])

#Завдання 4
game = ["gta v", "roblox", "terraria", "cs 2", "skyrim"]
while True:
    search = str(input())
    if search.lower() in game:
        print("Знайдено" , search.upper())
    elif search == 0:
        break
    else:
        print("Не знайдено", search.upper())