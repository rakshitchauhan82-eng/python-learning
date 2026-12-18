n = int(input("Enter number of contacts: "))
phone_book = {}

for i in range(n):
    name = input("Enter name: ")
    number = input("Enter phone number: ")
    phone_book[name] = number

search = input("Enter name to search: ")

if search in phone_book:
    print(f"{search}'s number is: {phone_book[search]}")
else:
    print(f"{search} is not in the phone book")