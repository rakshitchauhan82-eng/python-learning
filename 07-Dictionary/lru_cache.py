capacity = int(input("Enter capacity: "))
cache = {}

while True:
    print("1. Put  2. Get  3. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        key = int(input("Enter key: "))
        value = int(input("Enter value: "))

        if key in cache:
            del cache[key]
        elif len(cache) >= capacity:
            oldest = list(cache.keys())[0]
            del cache[oldest]

        cache[key] = value

    elif choice == "2":
        key = int(input("Enter key: "))

        if key in cache:
            value = cache[key]
            del cache[key]
            cache[key] = value
            print(f"Value: {value}")
        else:
            print("Value: -1")

    elif choice == "3":
        break

    else:
        print("Invalid choice")