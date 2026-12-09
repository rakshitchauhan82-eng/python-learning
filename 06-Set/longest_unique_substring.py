input_str = input("Enter a string: ")

window = set()
left = 0
best = 0

for right in range(len(input_str)):
    while input_str[right] in window:
        window.remove(input_str[left])
        left += 1

    window.add(input_str[right])

    if right - left + 1 > best:
        best = right - left + 1

print(f"Length of longest substring: {best}")