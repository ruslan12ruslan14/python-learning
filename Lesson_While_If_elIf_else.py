#Завдання 1
n1 = float(input())
if n1 > 0:
    print("Позитивне")
elif n1 < 0:
    print("Негативне")
else:
    print("це нуль")

#Завдання 2
password = "python123"
user_password = str(input())
if user_password == password:
    print("доступ дозволено")
else:
    print("доступ не дозволено")

#Завдання 3
balance = 1000
print("1 коштує 20, 2 коштує 40, 3 коштує 15")
price1 = 20
price2 = 40
price3 = 15
while True:
    product_n = int(input())
    if product_n == 1:
        if balance >= price1:
            print("ви купили товар номер 1")
            balance -= price1
            print("Ваш баланс:", balance)
        else:
            print("Недостатньо коштів")
    elif product_n == 2:
        if balance >= price2:
            print("ви купили товар номер 2")
            balance -= price2
            print("Ваш баланс:", balance)
        else:
            print("Недостатньо коштів")
    elif product_n == 3:
        if balance >= price3:
            print("ви купили товар номер 3")
            balance -= price3
            print("Ваш баланс:", balance)
        else:
            print("Недостатньо коштів")
    else:
        print("Не вірно введений номер товару")
        print("Ваш баланс:", balance)
        print("програма завершує роботу")
        break

#Завдання 4

age = int(input())
VIP = str(input("Ти маєш віп статус? (YES or NO):"))
if age >= 21:
    print("доступ дозволено")
elif age >= 18 and VIP == "YES":
    print("доступ дозволено")
else:
    print("доступ не дозволено")

#Завдання 5
#A
#B
#E