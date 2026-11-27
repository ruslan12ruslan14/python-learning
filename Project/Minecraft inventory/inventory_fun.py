import json
from rich.console import Console
from rich.table import Table

def show_interface(inventory):
    console = Console()
    table = Table(title="Інвентар")
    for num, i in enumerate(inventory, start=1):
        #print(num, i, end=" ")
        table.add_row(str(i),str(num))

    print("")
    console.print(table)
def add_item_command(inventory):
    try:
        slot = int(input("В який слот покласти предмет?"))
        if 9 >= slot >= 1:
            add_items_item = str(input("Який предмет хочете додати?"))
            inventory[slot - 1] = add_items_item
        else:
            print("Ви ввелили не правильний номер слоту.Має бути від 1 до 9")
        with open("inventory.json", "w") as file:
            json.dump(inventory, file)
    except ValueError:
        print("Це не цифра")

def remove_item_command(inventory):
    try:
        remove_items_ID = int(input("З якого слоту ви хочете викинути предмет?"))
        if 9 >= remove_items_ID >= 1:
            inventory[remove_items_ID - 1] = "Air"
        else:
            print("Ви ввелили не правильний номер слоту.Має бути від 1 до 9")
        with open("inventory.json", "w") as file:
            json.dump(inventory, file)
    except ValueError:
        print("Це не цифра")
def search_item_command(inventory,ID):

    for number,text in enumerate(inventory,start=1):
        if ID.lower() == text.lower():
            print(ID.lower(), "знайдений в", number, "слоті")
