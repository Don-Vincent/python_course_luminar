"""
Encapsulation

Property which contains the class variables and class functions in a cell like structure
Encapsulation is an OOP concept that combines data (attributes) and methods (functions) 
into a single class while restricting direct access to some data.
Example: A bank account keeps its balance private and allows users to modify it only 
through deposit and withdrawal methods
"""

class Bank_account:

    def __init__(self, balance):
        self.__balance = balance # private attribute

    def printbalance(self):
        print(self.__balance)

    def deposit(self, amount):
        self.__balance += amount

obj_1 = Bank_account(5000)
obj_1.__balance = -9999
obj_1.printbalance()
# output: 5000 The original private attribute remains unchanged.
obj_1.deposit(2000)
obj_1.printbalance() # output: 7000


        