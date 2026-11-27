#Завдання 1
def hello(name):
    print("привіт",name)
hello("Ruslan")
hello("Ivan")
hello("Sofia")

#Завдання 2
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b != 0:
        return a/b
    else:
        return 0
print(add(1,2))
print(subtract(41,41))
print(multiply(13,53))
print(divide(12,0))

#Завдання 3
def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False

print(is_even(5))

#Завдання 4
def maximum(a, b, c):
    if a > b and a > c:
        return a
    elif b > c and b > a:
        return b
    else:
        return c

print(maximum(1, 2, 3))

#Завдання 5
def clean_text(text):
    for i in text:
        if i == " ":
            text = text.replace(" ", "")
    return text
st = str(input())
print(clean_text(st))