# OOPS(Object Oriented Programming Systems)
# ======
# Its a programming concept
# python is a object oriented programming language

# OOPS contsins
#   class, object

# Class : Blueprint for creating an object
# Object: Instances of the class(blueprint)
# Method: Set of operations can execute by the object of a class. defined in class, object of a class can use these methods

# Constructor
# ===============
# A constructor in Python is a special method that automatically runs when you create a 
# new object from a class, primarily used to set up its initial attributes and state.
# In Python, constructors are defined using the __init__ method (often called a "dunder"
#  method because of the double underscores).Unlike regular methods that you have to call
#  manually, Python triggers __init__ automatically the moment you instantiate an object.

# class Dog:
#     # This is the constructor
#     def __init__(self, name, breed):
#         self.name = name    # Sets the object's name attribute
#         self.breed = breed  # Sets the object's breed attribute

# # Creating an object automatically runs __init__
# my_dog = Dog("Buddy", "Golden Retriever")

# print(my_dog.name)   # Output: Buddy
# print(my_dog.breed)  # Output: Golden Retriever
# =========================================================

# name = "hello" # here the name becomes an object of the class str
# print(type(name))
# name.upper() # As an object it can execute the methods defined in the class(str), similarly int, boolean etc          
# str(), list(), range()
# print(type(range(1, 10))) # <class 'range'>


# Attributes
# =============
# In Python, an attribute is any value, variable, or 
# function associated with an object. You access attributes using dot notation (object.attribute)
# In a class attributes/ values/ varaibles common to all objects are given as attributs inside it
# class Atm:
#     bank_name = "SBI"
#     branch = "Thodupuzha"
#     def __init__(self, name, balance):
#         self.name = name
#         self.balance = balance
#     def method_1(self):
#         print(f"Hii {self.name}, welocome to bank account, your balance is {self.balance}")

# here bank_name and branch are attributes common to all objects of the class

# Feature	            Instance Attributes	                            Class Attributes
# ========================================================================================================================
# Ownership	            Belongs to one specific object.	                Belongs to the class and is shared by all objects.
# Where defined	        Inside methods, usually __init__ using self.	Directly inside the class body, outside of any methods.
# Use case	            Unique data (e.g., a dog's name or age).	    Shared constants or defaults (e.g., species = "Canine").



# object class in python

# In Python, object is the built-in base class from which every other class automatically inherits. 
# Even when you create a new class without specifying a parent class, Python secretly makes object its ultimate parent.