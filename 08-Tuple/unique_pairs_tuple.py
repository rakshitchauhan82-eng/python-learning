numbers = list(map(int, input("Enter numbers separated by space: ").split()))
pairs = ()

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        pairs = pairs + ((numbers[i], numbers[j]),)

print(f"Pairs: {pairs}")