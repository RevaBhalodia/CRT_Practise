class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


head = Node(10)
second = Node(20)
third = Node(30)

head.next = second
second.prev = head

second.next = third
third.prev = second

third.next = head
head.prev = third

temp = head

for i in range(3):
    print(temp.data, end=" <-> ")
    temp = temp.next
print("None")