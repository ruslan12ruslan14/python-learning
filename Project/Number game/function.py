import random
import json

stats = {
    "games": 0,
    "wins": 0,
    "losses": 0,
    "best_attempts": None
}

try:
    with open("stats.json", "r") as file:
        data = json.load(file)
        stats["games"] = data["games"]
        stats["wins"] = data["wins"]
        stats["losses"] = data["losses"]
        stats["best_attempts"] = data["best_attempts"]
except FileNotFoundError:
    with open("stats.json", "w") as file:
        json.dump(stats, file)

def save_stats():
    with open("stats.json", "w") as f:
        json.dump(stats, f)

def show_menu():
    print("=== GUESS THE NUMBER ===\n"
          "1. Почати гру\n"
          "2. Статистика\n"
          "3. Налаштування складності\n"
          "0. Вихід")

def menu(command):
    global game
    if command == 1:
        Game.play(game)
    elif command == 2:
        for item, value in stats.items():
            print(f"{item}: {value}")
    elif command == 3:
        try:
            print("===Виберіть складність===\n"
                  "1. Легко: від 1 до 10, 5 спроб\n"
                  "2. Середньо від 1 до 50, 7 спроб\n"
                  "3. Складно від 1 до 100 10 спроб\n"
                  "4. Вихід у головне меню")
            user_say = int(input("> "))
            if user_say == 1:
                game.number = 10
                game.trys = 5
            elif user_say == 2:
                game.number = 50
                game.trys = 7
            elif user_say == 3:
                game.number = 100
                game.trys = 10
            else:
                pass
        except ValueError:
            print("Такої команди не існує")
class Game:
    def __init__(self, number, trys, win):
        self.number = number
        self.trys = trys
        self.win = win

    def play(self):
        try:
            self.win = False
            num = random.randint(1, self.number)
            trys = self.trys
            for i in range(self.trys):
                user_trys = int(input(f"Спробуй вгадати число від 1 до {self.number}\n"
                                      f"У вас залишилося {trys} спроиб(и): "))
                trys -= 1
                if user_trys > num:
                    print(f"{user_trys} > за загадане число")
                elif user_trys < num:
                    print(f"{user_trys} < за загадане число")
                if user_trys == num:
                    stats["best_attempts"] = self.trys - trys
                    print(f"Ти виграв :) {num} було загаданим числом")
                    self.win = True
                    stats["wins"] = stats["wins"] + 1
                    break
            if self.win == False:
                print("Ви програли :(")
                stats["losses"] = stats["losses"] + 1
            else:
                self.win = False
            stats["games"] = stats["games"] + 1
        except ValueError:
            print("Вводь тільки числа >:(")

    def end(self):
        pass
    def show_stats(self):
        pass
    def save_stats(self):
        pass

game = Game(10,5, False)