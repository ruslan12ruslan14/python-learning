import json
products = {}
total_money = 0

data = {
    "products": products,
    "total_money": total_money
}

def add_product():
    name = str(input("Ім'я==> ")).strip().lower()
    price = float(input("Ціна==> "))
    count = int(input("Кількість==> "))
    if name == "":
        print("Неможливо додати товар з пустою назвою")

    elif price >= 0 and count >= 0:
        products[name] = {"price": price, "count": count}
    else:
        print("Неможливо додати від'ємний товар чи ціну")
def show_products():
    for key, value in products.items():
        print(f"{key} -> Ціна:{value['price']}, кількість:{value['count']}")
def total_products_price():
    total_price = 0
    for key, value in products.items():
        total_price += value['price'] * value['count']
    return total_price
def search_product(name):
    if name in products:
        print(name.strip().lower(), products[name]['price'], products[name]['count'])
    else:
        print("Нічого не знайдено")
def delete_product(name):
    if name in products:
        del products[name]
        print("Товар видалено")
    else:
        print("Товар не знайдено")
def sell_product(name, count):
    if name in products:
        if products[name]['count'] >= count:
            if count >= 1:
                products[name]["count"] -= count
                data["total_money"] += products[name]["price"] * count
            else:
                print("Не можна продати нуль або меньше")
        else:
            print("Недостатньо товару")
    else:
        print("Товар не знайдено")

def save_data():
    with open("products.json", "w") as file:
        json.dump(data, file)
def load_data():
    global products, total_money, data
    try:
        with open("products.json", "r") as file:
            data = json.load(file)
            products = data["products"]
    except FileNotFoundError:
        with open("products.json", "w") as file:
            json.dump(data, file)

load_data()
while True:
    save_data()
    print("===Магазин===\n"
          "1. додати товар\n"
          "2. переглянути товари\n"
          "3. загальна вартість усіх товарів\n"
          "4. пошук товару\n"
          "5. видалити товар\n"
          "6. продати товар\n"
          "7. переглянути виручку\n"
          "8. вихід")
    try:
        command = int(input("==> "))
        if command == 1:
            add_product()
        elif command == 2:
            show_products()
        elif command == 3:
            print(total_products_price())
        elif command == 4:
            search = str(input("==> ")).strip().lower()
            search_product(search)
        elif command == 5:
            delete_product1 = str(input("==> ")).lower().strip()
            delete_product(delete_product1)
        elif command == 6:
            user_sell = str(input("==> ")).strip().lower()
            user_sell_count = int(input("==> "))
            sell_product(user_sell,user_sell_count)
        elif command == 7:
            print(data["total_money"])
        elif command == 8:
            break
        else:
            print("Такої команди не існує")
    except ValueError:
        print("Такої команди не існує")
