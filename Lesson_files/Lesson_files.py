import json
#Завдання 1
name = str(input("Як тебе звати? "))
with open("names.txt", "w", encoding = "utf-8") as file:
    file.write(name)

#Завдання 2
with open("names.txt", "r", encoding = "utf-8") as file:
    print(file.read())

#Завдання 3
note = str(input())
with open("note.txt", "a", encoding = "utf-8") as file:
    file.write(f"{note}\n")

#Завдання 4
player = {
    "name": "Steve",
    "lvl": 1,
    "Hp": 20
}
with open("player.json", "w", encoding = "utf-8") as file:
    json.dump(player, file,indent=4, ensure_ascii=False)

#Завдання 5
with open("player.json", "r", encoding = "utf-8") as file:
    player = json.load(file)
    player["lvl"] += 1
with open("player.json", "w", encoding = "utf-8") as file:
    json.dump(player, file,indent=4, ensure_ascii=False)
with open("player.json", "r", encoding = "utf-8") as file:
    print(file.read())

