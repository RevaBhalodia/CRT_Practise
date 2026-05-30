def is_valid(s):

    stack = []

    mapping = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for char in s:

        if char in mapping.values():
            stack.append(char)

        elif char in mapping.keys():

            if not stack or stack.pop() != mapping[char]:
                return False

    return len(stack) == 0


s = input("Enter parentheses: ")

if is_valid(s):
    print("Valid")
else:
    print("Invalid")
    