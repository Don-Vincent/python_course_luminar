# Advantages of OOPS
# ====================

# Inheritance
# Encapsulation
# Polymorphism
# Abstraction


# Inheritance
# ==============
# Inheritance in Python allows a new class (child/derived class) to acquire attributes and methods 
# from an existing class (parent/base class). This promotes code reusability and establishes a natural 
# hierarchy between classes
# In python ingeritance is supported by default
# It represents real world relationships really well

# Single Inheritance
# ======================================================
# class A(): # parent class(super class)
#     def method_1(self):
#         print("Hello")

# class B(): # child class(subn class) that inherits the parent class
#     def method_2(self):
#         print("Welcome to python")

# obj = B()
# obj.method_1() # the child class can use the functions and attributes of the parent class
# obj.method_2()

# =================================================================================
# object class in python

# In Python, object is the built-in base class from which every other class automatically inherits. 
# Even when you create a new class without specifying a parent class, Python secretly makes object its ultimate parent.

# =================================================================================


# Multiple Inheritance
# =====================
# A single child class inherits from two or more parent classes.
# Inherits more than one class

# class Mother:
#     def skills(self):
#         print("Gardening, Cooking")

# class Father:
#     def hobbies(self):
#         print("Painting, Reading")

# class Child(Mother, Father):
#     pass

# c = Child()
# c.skills()   # Inherited from Mother
# c.hobbies()  # Inherited from Father


# Multilevel Inheritance
# ===========================
# A class inherits from a child class, creating a chain of inheritance (Grandparent → Parent → Child).

# class Grandparent:
#     def family_name(self):
#         print("Smith")

# class Parent(Grandparent):
#     def house(self):
#         print("Owns a house")

# class Child(Parent):
#     def car(self):
#         print("Owns a car")

# c = Child()
# c.family_name()  # Inherited from Grandparent
# c.house()        # Inherited from Parent
# c.car()          # Defined in Child


#  Hierarchical Inheritance
# ============================================================
# Multiple child classes inherit from the same single parent class

# class Vehicle:
#     def start(self):
#         print("Vehicle started")

# class Car(Vehicle):
#     def drive(self):
#         print("Driving car")

# class Bike(Vehicle):
#     def ride(self):
#         print("Riding bike")

# car = Car()
# bike = Bike()
# car.start()   # Inherited from Vehicle
# bike.start()  # Inherited from Vehicle

# Hybrid Inheritance
# ========================
# A combination of two or more types of inheritance (such as hierarchical and multiple inheritance) 
# within the same program. Python uses Method Resolution Order (MRO) to determine which method to run 
# when classes share ancestors

# class School:
#     def info(self):
#         print("ABC High School")

# class Teacher(School):       # Hierarchical
#     def teach(self):
#         print("Teaching")

# class Student(School):       # Hierarchical
#     def study(self):
#         print("Studying")

# class TeachingAssistant(Teacher, Student):  # Multiple
#     def assist(self):
#         print("Assisting class")

# ta = TeachingAssistant()
# ta.info()    # From School
# ta.teach()   # From Teacher
# ta.study()   # From Student
# ta.assist()  # From TeachingAssistant
