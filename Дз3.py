from abc import ABC, abstractmethod

class User(ABC):  
    def __init__(self, id, username, initial_balance):
        self.id = id
        self.username = username
        self.__balance = initial_balance
   
    @property 
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Пополнение: {amount}. Текущий баланс: {self.__balance}")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Снятие: {amount}. Текущий баланс: {self.__balance}")
        else:
            print(f"Недостаточно денег или неверная сумма")

    @abstractmethod
    def get_role(self):
        pass

class Customer(User):
    def get_role(self):
        return "customer"

class Admin(User):
    def get_role(self):
        return "admin"

class Courier(User):
    def get_role(self):
        return "courier"

def print_user_info(user: User):
    print(f"ID: {user.id} | Username: {user.username} | Role: {user.get_role()} | Balance: {user.balance}")


c1 = Customer(1, "ali_dev", 0)
a1 = Admin(2, "root_boss", 5000)
cr1 = Courier(3, "fast_delivery", 100)

c1.deposit(1000)
c1.withdraw(300)

print("-" * 30)

users = [c1, a1, cr1]
for user in users:
    print_user_info(user)
