import inventory_fun
import json
try:
    with open("inventory.json","r") as file:
        inventory = json.load(file)
except FileNotFoundError:
    with open("inventory.json","w") as file:
        inventory = ["Air", "Air", "Air", "Air", "Air", "Air", "Air", "Air", "Air"]
        json.dump(inventory,file)
while True:
    inventory_fun.show_interface(inventory)
    main_command = str(input(
      "Введіть 1 для додавання предметів у інвертар\n"
      "Введіть 2 для видалення предметів з інвентарю\n"
      "Введіть назву предмета для отримання його номера\n"))
    if main_command == "0":
        break
    elif main_command == "1":
        inventory_fun.add_item_command(inventory)
    elif main_command == "2":
        inventory_fun.remove_item_command(inventory)
    else:
        inventory_fun.search_item_command(inventory,main_command)
