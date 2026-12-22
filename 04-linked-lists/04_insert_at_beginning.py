# ============================================================
# File: 04_insert_at_beginning.py
# Topic: Insert a new node at the beginning
# ============================================================

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def insert_at_beginning(head, data):
    new_node = Node(data)
    new_node.next = head            # new node points to old head
    return new_node                 # new node becomes the new head

def print_list(head):
    current = head
    while current:
        print(current.data, end=" -> ")
        current = current.next
    print("None")

head = None
head = insert_at_beginning(head, 30)
head = insert_at_beginning(head, 20)
head = insert_at_beginning(head, 10)

print_list(head)   # 10 -> 20 -> 30 -> None


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain inserting a node at the beginning of a linked list.
Use the code in 04_insert_at_beginning.py.

Also cover:
1. Why is insert at beginning O(1)?
2. Why do we return the new_node?
3. Difference between insert at beginning and insert at end
4. How would you implement this in a class based LinkedList?
"""
