mobiles = {
    "Samsung": {
        "model": "Galaxy S25",
        "price": 70000,
        "stock": 10,
        "rating": 4.5
    },
    "Apple": {
        "model": "iphone 15",
        "price": 80000,
        "stock": 5,
        "rating": 4.8
    },
    "Oneplus": {
        "model": "Nord CE 4",
        "price": 25000,
        "stock": 15,
        "rating": 4.2
    },
    "Redmi": {
        "model": "Redmi note 13",
        "price": 18000,
        "stock": 20,
        "rating": 4.0
    }
}

result = {}
for i in mobiles:
    result[i] = mobiles[i]["model"]
print(result)

# display the brand price and model of mobiles having stock above 10

for i in mobiles:
    if "stock" in mobiles[i]:
        if mobiles[i]["stock"] > 10:
            print(i, mobiles[i]["model"], mobiles[i]["price"])

print("\n")
# display the brand and model of items having price above 50k

for i in mobiles:
    if "price" in mobiles[i]:
        if mobiles[i]["price"] > 50000:
            print(i, mobiles[i]["model"])

# display the price and model of mobiles having rating above 4 and stock greater thatn or equal to 10

print("\n")
for i in mobiles:
    if "rating" and "stock" in mobiles[i]:
        if mobiles[i]["rating"] > 4 and mobiles[i]["stock"] >= 10:
            print(mobiles[i]["model"], mobiles[i]["price"])