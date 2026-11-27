#Завдання 1
player = {
    "name": "Steve",
    "lvl": 1,
    "Hp": 20
}
print(player["name"])
print(player["lvl"])
print(player["Hp"])

#Завдання 2
game = {
    "GTA V": 50,
    "GTA VI": 100,
    "Minecraft": 40
}
game["Terraria"] = 20
game["GTA V"] = 130
game.pop("GTA VI")
print(game)

#Завдання 3
inventory = {
    "Dimond": 1,
    "Gold": 1
}
while True:
    for key, value in inventory.items():
        print(f"{key}: {value}")
    add_item = str(input("Який предмет хочите додати? "))
    item_count = int(input("Скільки предметів ви хочите додати?"))
    inventory[add_item] = item_count
    if add_item == "0":
        break

#Завдання 4
for key, value in inventory.items():
    print(f"{key}: {value}")

#Завдання 5
def get_price():
    search1 = False
    search = str(input()).lower()
    for key,i in game.items():
        if search == key.lower():
            print(f"{key}: {game[key]}")
            search1 = True
    if search1 == False:
        print(f"{search} не знайдено")
    search1 = False
while True:
    get_price()

