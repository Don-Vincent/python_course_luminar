# define a function to add two numbers

"""
A lambda function in Python is a small, anonymous (nameless) function defined in a single line using the lambda keyword. 
Unlike regular functions created with def, a lambda function can take any number of arguments,
but it is restricted to a single expression whose result is automatically returned without needing a return statement

Basic syntax:
lambda arguments: expression

# Standard function using def
def add(x, y):
    return x + y

# Equivalent lambda function
lambda x, y: x + y
"""

# total = lambda n1, n2: n1 + n2
# print(total(10, 15))

# write a function to return the list of even numbers from a given list

# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# even_list = lambda nums: [x for x in nums if x % 2 == 0]
# print(even_list(numbers))


# function to return the lenght of each word from a strinh

# sentence = "Python is a programming language"
# word_charcount = lambda text: {word : len(word) for word in text.split()}
# print(word_charcount(sentence))


words = ["apple", "orange", "cherry", "grapes"]
# return words having length above or equal to 5 in a list

result = lambda list: [x for x in list if len(x) >= 5]
print(result(words))