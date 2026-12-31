n = int(input("Enter number of accounts: "))
accounts = []

for i in range(n):
    number = int(input("Enter account number: "))
    name = input("Enter name: ")
    balance = int(input("Enter balance: "))
    accounts.append((number, name, balance))

if len(accounts) == 0:
    print("No accounts")
else:
    richest = accounts[0]
    total = 0

    for acc in accounts:
        total += acc[2]

        if acc[2] > richest[2]:
            richest = acc

    print(f"Highest balance: {richest[1]} ({richest[2]})")
    print(f"Total balance: {total}")