input_str = input("Enter a string: ").lower()
letters = set()

for i in input_str:
    if i.isalpha():
        letters.add(i)

if len(letters) == 26:
    print("String is a pangram")
else:
    print("String is not a pangram")