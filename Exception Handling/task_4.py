# write a function register_vote(age) that checks if a user is eligible to vvote
# if age < 18 raise value error with a message
# if age is negative raise vakue error witha message("Age cannot be negative")
# otherwise return "Registration successfull"

def register_vote(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    elif age < 18:
        raise ValueError("Not eligible to vote")
    else:
        print("Registration successfull")
age = int(input("Enter the age: "))
try:
    register_vote(age)
except Exception as e:
    print(e)