"""
write a python program with a class Shoppingcart that stores items and their prices.
create methods to add, remove, view items and calculate the total
Display this menu until the user chooses Exit:

Add item
Remove item
View cart
Show total
Exit
"""

class ShoppingCart:
    def __init__(self):
        self.cart = {}
    def add_item(self, item_name, price):
        self.cart[item_name] = price
        print(f"{item_name} has been added successfully to the cart.")

    def remove_item(self, item_name):
        if item_name in self.cart:
            self.cart.pop(item_name)
            print(f"{item_name} has been removed from the cart.")
        else:
            print("Item not present in the cart")

    def view_cart(self):
        print(f"Here is your cart items..")
        print("=" * 10)
        print(self.cart)
    def total(self):
        result = sum(self.cart.values())
        print(f"The total cart amount is {result}. ")
    def exit(self):
        print("Thank You, visit again")


obj_1 = ShoppingCart()
while(True):

    opt = int(input("1. Add item\n2. Remove item\n3. View Cart\n4. Show total\n5. Exit\nEnter option: "
    ""))
    if opt == 1:
        item_name = input("Enter the item name: ")
        price = int(input("Enter the price: "))
        obj_1.add_item(item_name, price)
    elif opt == 2:
        item_name = input("Enter the item name: ")
        obj_1.remove_item(item_name)
    elif opt == 3:
        obj_1.view_cart()
    elif opt == 4:
        obj_1.total()
    elif opt == 5:
        obj_1.exit()
        exit()    

