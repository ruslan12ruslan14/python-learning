class Bank:
    def __init__(self,balance,ID):
        self.ID = ID
        self.balance = balance
    def show_info(self, ):
        print(self.balance)
    def deposit(self,money):
        self.balance += money
        print(self.balance)
    def withdraw(self,money):
        if self.balance >= money:
            self.balance -= money
            print(self.balance)
        else:
            print("Not enough money")

user1 = Bank(1000,1)
user2 = Bank(500,2)

user1.deposit(300)
user2.withdraw(200)
user2.withdraw(500)
