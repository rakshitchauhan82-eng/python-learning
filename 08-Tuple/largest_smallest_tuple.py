numbers = tuple(map(int, input("Enter numbers separated by space: ").split()))

if len(numbers) == 0:
    print("Tuple is empty")
else:
    largest = numbers[0]
    smallest = numbers[0]

    for i in numbers:
        if i > largest:
            largest = i
        if i < smallest:
            smallest = i

    print(f"Largest number: {largest}")
    print(f"Smallest number: {smallest}")