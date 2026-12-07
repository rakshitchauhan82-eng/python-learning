numbers = list(map(int, input("Enter numbers separated by space: ").split()))

seen = set()
found = False

for i in numbers:
    if i in seen:
        print(f"First repeating element is: {i}")
        found = True
        break
    seen.add(i)

if not found:
    print("No repeating element")