numbers = [10, 20, 30]
for i in range(0,3):
    print(numbers[i])

def multiply(a, b):
    result = a * b
    return result
print(multiply(5, 4))

balance = 1000
def deposit(money):
    global balance
    balance += money
deposit(500)
print(balance)

inventory = {
    "Diamond": 5,
    "Iron": 10
}
inventory["Gold"] = 0
inventory["Gold"] += 3
print(inventory)

class Player:
    def __init__(self, hp):
        self.hp = hp

    def heal(self, amount):
        self.hp += amount

player = Player(20)
player.heal(5)

print(player.hp)