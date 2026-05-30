stack = []

# Push
stack.append(10)
stack.append(20)
stack.append(30)

print("Stack:", stack)

# Pop
removed = stack.pop()
print("Popped:", removed)

# Peek
print("Top Element:", stack[-1])

print("Final Stack:", stack)
