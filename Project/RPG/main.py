import function as f
import json

Steve = f.Hero("Steve",100,200,[])

try:
    with open("save.json","r") as file:
        save = json.load(file)
        Steve.hp = save["hp"]
        Steve.name = save["name"]
        Steve.coins = save["coins"]
        Steve.inventory = save["inventory"]
except FileNotFoundError:
    with open("save.json", "w") as file:
        hero_base_info = {"name": "Steve",
                          "hp": 100,
                          "coins": 200,
                          "inventory": []}
        json.dump(hero_base_info, file)

def save():
    with open("save.json", "w") as file:
        hero_info = {"name": Steve.name, "hp": Steve.hp, "coins": Steve.coins, "inventory": Steve.inventory}
        json.dump(hero_info, file)
        print("Гра успішно збережена")

while True:
    if Steve.hp > 100:
        Steve.hp = 100
    if Steve.hp <= 0:
        print("Ви померли")
        break
    f.show_menu()
    try:
        command = int(input())
        if command == 5:
            save()
        elif command == 0:
            print("Кінець гри")
            break
        elif 1 <= command <= 4:
            f.menu(command,Steve)
        else:
            print("Ви ввели не правильну команду")
    except ValueError:
        print("Ви ввели не правильну команду")