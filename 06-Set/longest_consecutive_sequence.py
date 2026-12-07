numbers = list(map(int, input("Enter numbers separated by space: ").split()))
num_set = set(numbers)
longest = 0

for i in num_set:
    if i - 1 not in num_set:
        current = i
        length = 1

        while current + 1 in num_set:
            current += 1
            length += 1

        if length > longest:
            longest = length

print(f"Length of longest consecutive sequence: {longest}")