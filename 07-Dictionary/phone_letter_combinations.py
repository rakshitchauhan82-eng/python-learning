digits = input("Enter digits (2-9): ")

keypad = {
    "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
    "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"
}

if digits == "":
    print("Combinations: []")
else:
    result = [""]

    for d in digits:
        new_result = []

        for combo in result:
            for letter in keypad[d]:
                new_result.append(combo + letter)

        result = new_result

    print(f"Combinations: {result}")