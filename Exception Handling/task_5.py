# create a function atm_withdraw(balance, amount)
# if the amount is less than or equal to 0 raise value error with("withdraw should be above 0")
# if amount > balance raise runtime error with("insuffucuent funds")
# otherwise return the  balance

def atm_withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("withdraw should be above 0")
    elif amount > balance:
        raise RuntimeError("Insufficient funds")
    else:
        print("Balance: ", balance - amount)
balance = int(input("Enter the balance: "))
amount = int(input("Entet the amount: "))

try:
    atm_withdraw(balance, amount)
except Exception as e:
    print(e)