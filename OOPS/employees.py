# create a class employee with methods
# method 1: employee need to enter name and salary
# method 2: to add bonus of 20% to his salary and return his total salary

class Employee:
    company_name = "NOV"
    place = "Kochi"
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        print(f"Hi {self.name}, welcome to {self.company_name} ")
    def bonus(self):
        self.salary = self.salary * 1.2
        print(f"Hi {self.name}, Your salary plus bonus is {self.salary}") 
emp1 =  Employee("Don", 10000)
emp1.bonus()
