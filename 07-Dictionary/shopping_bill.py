n = int(input("Enter number of items: "))
bill = {}

for i in range(n):
    item = input("Enter item name: ")
    price = int(input("Enter price: "))
    quantity = int(input("Enter quantity: "))
    bill[item] = {"price": price, "quantity": quantity}

total = 0

for item in bill:
    cost = bill[item]["price"] * bill[item]["quantity"]
    print(f"{item}: {bill[item]['price']} x {bill[item]['quantity']} = {cost}")
    total += cost

print(f"Total bill: {total}")