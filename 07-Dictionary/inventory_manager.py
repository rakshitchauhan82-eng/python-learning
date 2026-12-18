stock = {}

while True:
    print("1. Add  2. Sell  3. Show  4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        item = input("Enter item: ")
        qty = int(input("Enter quantity: "))

        if item in stock:
            stock[item] += qty
        else:
            stock[item] = qty

        print(f"Added {qty} {item}")

    elif choice == "2":
        item = input("Enter item: ")
        qty = int(input("Enter quantity: "))

        if item in stock and stock[item] >= qty:
            stock[item] -= qty
            print(f"Sold {qty} {item}")
        else:
            print(f"Not enough stock for {item}")

    elif choice == "3":
        print(f"Stock: {stock}")

    elif choice == "4":
        break

    else:
        print("Invalid choice")