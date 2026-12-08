numbers = list(map(int, input("Enter numbers separated by space: ").split()))
k = int(input("Enter k: "))

window = set()
found = False

for i in range(len(numbers)):
    if numbers[i] in window:
        found = True
        break

    window.add(numbers[i])

    if len(window) > k:
        window.remove(numbers[i - k])

if found:
    print(f"Duplicate found within distance {k}")
else:
    print(f"No duplicate found within distance {k}")