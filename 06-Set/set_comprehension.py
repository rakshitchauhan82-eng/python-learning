numbers = list(map(int, input("Enter numbers separated by space: ").split()))

squares = {i * i for i in numbers}

print(f"Set of squares: {squares}")