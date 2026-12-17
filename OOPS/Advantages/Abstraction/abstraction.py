
""" 
Abstraction

Abstraction in Python OOP is the practice of hiding complex internal implementation details 
and exposing only the essential features or interfaces to the user. It separates what an object 
does from how it does it, making large codebases easier to understand, maintain, and scale

Python does not have built-in abstract keywords like Java or C++. Instead, you achieve formal 
abstraction using the built-in abc (Abstract Base Classes) module

Abstract Base Class (ABC). A blueprint class that cannot be instantiated directly

Abstract Method (@abstractmethod). A method declared inside an abstract class without any 
implementation. Any concrete child class inheriting from the abstract class must override 
and implement all abstract methods, or Python will raise a TypeError.

the Payment class sets a rule that every payment method (Upi, Netbanking, etc.) must have 
a pay method, allowing your main checkout system to process payments uniformly without caring
about bank APIs or UPI protocols.
"""
from abc import ABC, abstractmethod

# Abstract Base Class
class PaymentProcessor(ABC):
    
    @abstractmethod
    def pay(self, amount):
        pass  # Subclasses must define how payment happens

    def receipt(self, amount):
        # Concrete method shared by all subclasses
        print(f"Processed payment of ₹{amount}")

# Concrete Subclasses
class UPIPayment(PaymentProcessor):
    def pay(self, amount):
        print(f"Connecting to UPI gateway for ₹{amount}...")
        self.receipt(amount)

class CardPayment(PaymentProcessor):
    def pay(self, amount):
        print(f"Authorizing credit card for ₹{amount}...")
        self.receipt(amount)

# Usage
# processor = PaymentProcessor()  -> Raises TypeError (cannot instantiate)

upi = UPIPayment()
upi.pay(500)
