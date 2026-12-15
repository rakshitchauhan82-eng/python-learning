input_str = input("Enter a string: ")

window = {}
left = 0
best = 0

for right in range(len(input_str)):
    ch = input_str[right]

    if ch in window:
        window[ch] += 1
    else:
        window[ch] = 1

    while len(window) > 2:
        left_ch = input_str[left]
        window[left_ch] -= 1

        if window[left_ch] == 0:
            del window[left_ch]

        left += 1

    if right - left + 1 > best:
        best = right - left + 1

print(f"Length of longest substring: {best}")