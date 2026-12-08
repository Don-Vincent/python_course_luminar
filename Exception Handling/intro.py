# Exception handling is used ot catch and manage th runtime errors like invalid input(zero division, timeout,..)
# so the program can recover instead of crashing
# num_1 = int(input("Enter the first number"))
# num_2 = int(input("Enter the second number"))
# try:
#     result = num_1 / num_2
#     print("Thank You")
#     print(f"Your result is {result}")
# except:
#     print("Zero division not possible")


# try:  this block contains the code that may cacuse an error
# except: it contains the code to handle the error if if occurs in try block

# ========================================================================

# filename = input("Enter the file name: ")

# try:
#     file = open(filename, "r")
#     print(file.read())
#     file.close()
# except:
#     print("File does'nt exist")
# ========================================================================

# Ask user to input a index valuse and display the element from the list given
# also handle the exception if any occur
items = ["python", "hello", True, 10]

ind = int(input("Enter the index value: "))
try:
    print(items[ind])
except:
    print("Index out of range")