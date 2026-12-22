# Node class and creating a simple linked list

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Creating nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

# Linking them
node1.next = node2
node2.next = node3

# Now node1 is the head of the list: 10 -> 20 -> 30 -> None
print(node1.data)
print(node1.next.data)
print(node1.next.next.data)
