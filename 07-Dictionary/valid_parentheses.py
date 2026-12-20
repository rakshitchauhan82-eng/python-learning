input_str = input("Enter brackets: ")

pairs = {")": "(", "}": "{", "]": "["}
stack = []
valid = True

for ch in input_str:
    if ch in "({[":
        stack.append(ch)
    elif ch in pairs:
        if len(stack) == 0 or stack[-1] != pairs[ch]:
            valid = False
            break
        stack.pop()

if len(stack) != 0:
    valid = False

if valid:
    print("Brackets are valid")
else:
    print("Brackets are not valid")
    