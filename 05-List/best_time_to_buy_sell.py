prices = list(map(int, input("Enter prices separated by space: ").split()))

if len(prices) == 0:
    print("List is empty")
else:
    min_price = prices[0]
    max_profit = 0

    for price in prices:
        if price < min_price:
            min_price = price
        elif price - min_price > max_profit:
            max_profit = price - min_price

    print(f"Maximum profit is: {max_profit}")