# Ask the user to enter two numbers and return the division
try:
    num_1 = int(input("Enter number 1:"))
    num_2 = int(input("Enter number 2:"))
    result = num_1 / num_2
    print(result)
except ValueError:
    print("Enter a valid integer input")
except ZeroDivisionError:
    print("Zero division is not possible")