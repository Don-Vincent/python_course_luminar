# raise
# =======
"""
The raise keyword in python is used to manually trigger or throw an exception
it halts normal execution and forces the program to switch to an error handling except block.
if no except block intercepts it, the program will terminate and display a traceback.
"""

age = int (input("Enter the age:"))
if age <= 0:
    raise ValueError("Enter age above 0")
else:
    print("Thank you")