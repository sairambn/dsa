# ============================================================
# File: 03_insert_at_end.py
# Topic: Insert a new node at the end of Linked List
# ============================================================

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def insert_at_end(head, data):
    new_node = Node(data)

    if head is None:                # if list is empty
        return new_node

    current = head
    while current.next:             # go to the last node
        current = current.next

    current.next = new_node
    return head

def print_list(head):
    current = head
    while current:
        print(current.data, end=" -> ")
        current = current.next
    print("None")

head = None
head = insert_at_end(head, 10)
head = insert_at_end(head, 20)
head = insert_at_end(head, 30)

print_list(head)


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain how to insert a node at the end of a linked list.
Use the code in 03_insert_at_end.py.

Also explain:
1. Why do we check if head is None?
2. Why do we return the head?
3. Time complexity of insert at end
4. How to insert at a given position
5. Common edge cases to handle
"""
