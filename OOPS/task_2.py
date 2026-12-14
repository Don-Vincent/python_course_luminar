"""Create a class named NumberOperations to perform different mathematical operations using instance methods.
1. Constructor (__init__)
Initialize the following attribute:

- number
2. Implement the following methods
Method	Functionality
check_prime()	Check whether the given number is prime or not.
factorial()	Calculate and return the factorial of the number.
get_factors()	Find and return all factors of the number in a list."""

class Number_Operations:

    def __init__(self, number):
        self.number = number

    def check_prime(self):
        for i in range(2, self.number):
            if self.number % i == 0:
                print("This is not a prime number.")
                break
        else:
            print("This is a prime number.")
    def factorial(self):
        fact = 1
        for i in range(1, self.number + 1):
            fact *= i
        # print("The factorial of the number is:", fact)
        return fact
    def get_factors(self):
        return [x for x in range(1, self.number + 1) if self.number % x == 0]

num = int(input("Enter a number: "))
obj_1 = Number_Operations(num)
obj_1.check_prime()
print("The factorial of the number is:",obj_1.factorial())
print(obj_1.get_factors())