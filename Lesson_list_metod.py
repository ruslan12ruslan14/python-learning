#Завдання 1
game = ["GTA V", "Roblox", "terraria", "CS 2", "skyrim","Bloons TD6"]
print(len(game))

#Завдання 2
names = ["Петро","Олександр","Софія","Руслан"]
names.insert(2,"Іван")
names.remove("Софія")
print(names)

#Завдання 3
minecraft_items = ["Вугілля","Діамант","Незирит","Кварц","Золото"]
delete_item = minecraft_items.pop(2)
print(minecraft_items,"видалений:",delete_item)

#Завдання 4
n1 = [1,4234,4256,3673,634,7356,1423]
n1.sort()
print("За зростанням: ",n1)
n1.sort(reverse=True)
print("За спаданням: ",n1)

#Завдання 5
numbers = [5, 2, 5, 8, 5, 1, 2]
print(numbers.count(5))
print(numbers.index(8))
print(numbers.count(2))

