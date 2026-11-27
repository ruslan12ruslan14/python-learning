user_balance = 1000
def buy(user_command):
    global user_balance
    for key,value in mine_shop.items():
        if user_command == key.lower().strip():
            if value <= user_balance:
                print(f"Ви успішно купили {key} за {value} діамантів")
                user_balance -= value
            else:
                print("Недостатньо діамантів")
            return

    print("Товар", user_command, "не знайдено")

mine_shop = {
    "Саттуетка": 5,
    "Тотем безсмертя": 10,
    "Незеритовий злиток": 50
}
while True:
    for key,value in mine_shop.items():
        print(key,"коштує",value,"діамантів")
    print(user_balance, "діамантів ви маєте")
    main_command = str(input()).lower().strip()
    buy(main_command)

