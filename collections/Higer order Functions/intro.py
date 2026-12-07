# Higer order functions
# ============================
# Map, Filter, Reduce


# Map
# ========
# Applies the given function to every item from the iterable given and returns the transformed result


# syntax --> map(function, iterable) 

# arr = [1, 2, 3, 4, 5]

# defining a separate function
# def square(n):
#     return n ** 2
# print(list(map(square, arr)))


# using lambda
# print(list(map(lambda x: x ** 2, arr)))

# to read a list from a single line of input
# arr = list(map(int, input().split()))
# print(arr)

# wap to return the cube of number from 1 to 6

# print(list(map(lambda x: x ** 3, range(1, 7))))
# ===========================================

# Filter
# =========
# returns the values that satisfy the condition from the iterble given
# return the number that we passed if it satisfies the condition, in map it return the output obtained from appliying the function

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# print(list(filter(lambda x: x % 2 == 0, numbers)))

# return a list of numbers divisible by 3 and 5 from 1 to n using filer function

# n = 50
# print(list(filter(lambda x: x % 3 == 0 and x % 5 == 0, range(1, n + 1))))
# ======================================================================

# Reduce
# =======

# Applies a function to all elements in an iterable and converting it into a single output value(like sum, products.. 
# of numbers in a iterable)
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# reduce() --> is defined in a file functiontools.py
# from functools import reduce
# print(reduce(lambda n1, n2: n1 + n2, numbers))
# n1 = 1 n2 = 2
# n1 = 3 n3 = 4
# ......etc
# name = "Don Vincent"
# print(name)
# ===============================================================

"""
Exception Handling
File Handling

"""
# r = int(input("Enter number of rows:"))
# c = int(input("Enter number of columns:"))
# for i in range(1, r + 1):
#     if i == 1 or i == r:
#         print("*" * c)
#     else:
#         print("*" + " " * (c - 2) + "*")
# print()
# r = int(input("Enter number of rows:"))
# c = int(input("Enter number of columns:"))
# for i in range(1, r + 1):
#     if i == 1 or i == r:
#         print("* " * c)
#     else:
#         print("* " + "  " * (c - 2) + "*")

n = int(input("Enter a number: "))
for i in range(1, n + 1):
    print("  " * (n - i) + "* " * i)