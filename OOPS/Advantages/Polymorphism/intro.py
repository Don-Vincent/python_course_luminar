"""
Polymorphism

Polymorphism in Python is the ability of a single function, method, or operator to behave differently 
depending on the object or data type it is acting upon.

It allows flexibility and reusability in code as the same object can be used with different types of objects
"""

# Method Overriding(Example for polymorphism)
# ===================

# class Parent:

#     def greet(self):
#         print("Hello I am parent.")
# class Child(Parent):

#     def greet(self): # method overriding, override the method inherited from the parent. I t allows same method to be used
#         # in both parent and child in different forms
#         print("Hello i am child")
# obj = Child()
# obj.greet()
# ====================================================

# Duck Typing
# ============
# If an object has the method, python allows it to be used regardless of the class hierarchy or inheritance.
class A:
    def method_1(self):
        print("From class A")
class B:
    def method_1(self):
        print("From class B")
class C:
    def method_1(self):
        print("From class C")
for i in [A(), B(), C()]:
    i.method_1()


