cart = {
    101: {
        "customer": "Arun",
        "products": {
            "Laptop":{
                "price": 50000,
                "quantity": 1
            },
            "Mouse": {
                "price": 500,
                "quantity": 2
            }
        }

    },
    102: {
        "customer": "Rahul",
        "products": {
            "Mobile": {
                "price": 50000,
                "quantity": 5
            },
            "Keyboard": {
                "price": 700,
                "quantity": 12
            }

        }
    }

}

# print(cart[101]["products"]["Laptop"])

# print(cart[101]["products"]["Mouse"]["quantity"])

# cart[102]["products"]["speaker"] = {"price": 10000, "quantity": 3}

# print(cart[102]["products"]["speaker"])

# print()

# display the customer names and their product names

for i, j in cart.items():
    print(j["customer"], end = '-')

    for product in j["products"]:
        print(product, end = " ")
    print()

print()    

# display the total amount/budget of customer
for i, j in cart.items():
    print(j["customer"], end = " ")
    budget = 0
    for k, h in j["products"].items():
        budget += h["price"] * h["quantity"]
    print(budget)

print()
# for arun only
for id, details in cart.items():
    if details["customer"] == "Arun":
        total = 0

        for product, info in details["products"].items():
            total += info["price"] * info["quantity"]

        print("Arun -", total)

print()

# display total amout of price of mouse be paid by arum

total = cart[101]["products"]["Mouse"]["price"] * cart[101]["products"]["Mouse"]["quantity"]
print(total)

print()


# display the total number of products in the cart

total = 0
for id, details in cart.items():
    for product, info in details["products"].items():
        total += info["quantity"]

print(total)