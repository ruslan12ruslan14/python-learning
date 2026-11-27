import shop

def show_menu():
    print("1. Інформація про героя\n"
          "2. Отримати шкоду\n"
          "3. Відновити HP\n"
          "4. Купити предмет\n"
          "5. Зберегти гру\n"
          "0. Вийти")

def menu(commands,hero):
    if commands == 1:
        hero.show_info()
    elif commands == 2:
        hero.take_damage()
    elif commands == 3:
        hero.heal()
    elif commands == 4:
        hero.open_shop()
class Hero:
    def __init__(self,name,hp,coins,inventory):
        self.name = name
        self.hp = hp
        self.coins = coins
        self.inventory = inventory
    def show_info(self):
        print("Ім'я:", self.name)
        print("Здоров'я:", self.hp)
        print("Золото:", self.coins)
        if len(self.inventory) == 0:
            print("Пусто")
        else:
            for i in self.inventory:
                print(i)
    def take_damage(self):
        try:
            damage = int(input("Скільки шкоди нанести?"))
            if damage > 0:
                self.hp = self.hp - damage
            else:
                print("Це не шкода")
        except ValueError:
            print("Це не команда")
    def heal(self):
        try:
            healing = int(input("Скільки здоров'я відновити?"))
            self.hp = self.hp + healing
        except ValueError:
            print("Це не команда")
    def add_item(self, item):
        self.inventory.append(item)
    def buy_item(self):
        item = str(input("Що ти хочеш купити?"))
        if item in shop.shop:
            if shop.shop[item] <= self.coins:
                print(f"Вітаю з покупкою {item}")
                self.inventory.append(item)
                self.coins -= shop.shop[item]
                return
            else:
                print("У вас недоштатньо коштів")
        else:
            print("Такого предмету не існує")
    def open_shop(self):
        for item,value in enumerate(shop.shop):
            print(item+1,value,f"коштує {shop.shop[value]}")
        Hero.buy_item(self)
