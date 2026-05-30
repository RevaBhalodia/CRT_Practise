stack = []

string = input("Enter String: ")

for ch in string:
    stack.append(ch)

reversed_string = ""

while stack:
    reversed_string += stack.pop()

print("Reversed String:", reversed_string)
