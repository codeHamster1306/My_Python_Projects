from inventory import inventory

item_list = {
    'biscuits': 50,
    'bread': 45,
    'dal': 100,
    'curd': 38,
    'maggi': 120,
    'milk': 52,
    'aata': 450,
    'oats': 50,
    'butter':60,
    'eggs':10,
    'sugar':50,
    'tea':80
}

print("available items:")
print(item_list)
print()
# print(item_list.keys())

user_list = {}
def user_cart():
    no_items = int(input("Enter the number of items to be bought: "))
    for i in range(no_items):
        key =input("Enter the item: ")
        value=int(input("enter the quantity: "))
        if inventory[key] <= 0 or inventory[key] < value:
            print("out of stock")
        else:
            inventory[key] -= value
        if key in item_list.keys():
            user_list.update({key:value})
        else:
            print("item not available")

    print(f"Your chosen list: {user_list}")
    print()


def total_bill():
    bill = 0
    for item, quantity in user_list.items():
        if item in item_list:
            r = item_list[item]
            bill += r*quantity

    print(f"Total bill:{bill}")
    print()


# try:
#     cont = 'y'
#     while cont == 'y':
#         user_cart()
#         cont = input("Do you want to add more?(y/n): ")
#     total_bill()
#
#     print('---------------------------------------------------')
#     print(f"stock:{inventory.items()}")
# except:
#     print("something went wrong! please try again")

cont = 'y'
while cont == 'y':
    user_cart()
    cont = input("Do you want to add more?(y/n): ")
total_bill()

print('---------------------------------------------------')
print(f"stock:{inventory.items()}")
