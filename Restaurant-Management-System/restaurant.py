# Restaurant Management System

menu = {
    "Pizza": 120,
    "Burger": 80,
    "Pasta": 100,
    "Coffee": 50
}

total_bill = 0

print("===== Welcome to Restaurant =====")
print("\nMenu:")
for item, price in menu.items():
    print(item, "=", price)

while True:

    food = input("\nEnter food item: ")

    if food in menu:
        total_bill += menu[food]
        print(food, "added to your order")
    else:
        print("Item not available")

    another = input("Do you want to order another item? (yes/no): ")

    if another == "no":
        break

print("\n===== Total Bill =====")
print("Your total bill is =", total_bill)

print("Thank You! Visit Again")
