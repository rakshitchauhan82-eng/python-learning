numbers = list(map(int, input("Enter numbers separated by space: ").split()))
freq = {}
found = False

for i in numbers:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

for key in freq:
    if freq[key] > len(numbers) // 2:
        print(f"Majority element is: {key}")
        found = True
        break

if not found:
    print("No majority element")