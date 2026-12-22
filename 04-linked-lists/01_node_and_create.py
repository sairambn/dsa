# ============================================================
# File: 01_node_and_create.py
# Topic: Creating a Node and simple Linked List
# ============================================================

class Node:
    def __init__(self, data):
        self.data = data        # value stored in the node
        self.next = None        # pointer to the next node

# Creating individual nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

# Linking the nodes
node1.next = node2
node2.next = node3

# Now the list looks like: 10 -> 20 -> 30 -> None
print(node1.data)
print(node1.next.data)
print(node1.next.next.data)


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am a beginner learning Linked Lists in Python.
Explain the Node class and how we create a linked list using the code in 01_node_and_create.py.

Also explain:
1. Why do we need a class for Node?
2. What does self.next = None mean?
3. Difference between array and linked list
4. Draw the memory representation of this linked list
5. Common mistakes beginners make while creating linked lists
"""
