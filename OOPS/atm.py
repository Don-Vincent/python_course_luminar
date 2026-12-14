# create a class with methods
# method 1: user needs to enter the balance and name
# method 2: method used to deposit an amount in his account
# method 3: method used to withdraw an amojnt if withdraw is less than balance

# class Atm:
#     def method_1(self, name, balance):
#         self.name = name
#         self.balance = balance
#         print(f"Hii {name}, welocome to bank account, your balance is {balance}")
    
#     def method_2(self, deposite):
#         self.balance += deposite
#         print(f"Hi {self.name}, your deposite is successful, your balance is {self.balance}")
#     def method_3(self, withdraw):
#         if self.balance < withdraw:
#             print(f"Hi {self.name}, insufficient balance")
#         else:
#             self.balance -= withdraw
#             print(f"Hi {self.name}, withdraw successful, available balance is {self.balance}")
# obj = Atm()
# obj.method_1("Don", 1000)
# obj.method_2(500)
# obj.method_3(250)

class Atm:
    bank_name = "SBI"
    branch = "Thodupuzha"
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
    def method_1(self):
        print(f"Hii {self.name}, welocome to bank account, your balance is {self.balance}")
    
    def method_2(self, deposite):
        self.balance += deposite
        print(f"Hi {self.name}, your deposite is successful, your balance is {self.balance}")
    def method_3(self, withdraw):
        if self.balance < withdraw:
            print(f"Hi {self.name}, insufficient balance")
        else:
            self.balance -= withdraw
            print(f"Hi {self.name}, withdraw successful, available balance is {self.balance}")
obj = Atm("Don", 1000)
obj.method_1()
obj.method_2(500)
obj.method_3(250)
print(obj.bank_name)
print(obj.branch)