n = int(input("Enter n: "))
memo = {0: 0, 1: 1}

for i in range(2, n + 1):
    memo[i] = memo[i - 1] + memo[i - 2]

print(f"{n}th Fibonacci number is: {memo[n]}")