class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


head = Node(10)
second = Node(20)
third = Node(30)

head.next = second
second.next = third
third.next = head

temp = head

for i in range(3):
    print(temp.data, end=" -> ")
    temp = temp.next
print("None")
