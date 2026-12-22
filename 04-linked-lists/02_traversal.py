# ============================================================
# File: 02_traversal.py
# Topic: How to traverse a Linked List
# ============================================================

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def print_list(head):
    current = head
    while current:
        print(current.data, end=" -> ")
        current = current.next
    print("None")

# Create list: 10 -> 20 -> 30
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)

print_list(head)


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain how linked list traversal works using the code in 02_traversal.py.

Also cover:
1. Why do we use a temporary variable 'current'?
2. What happens if we do head = head.next inside the loop without a temporary variable?
3. Time complexity of traversal
4. How to find the length of a linked list
5. How to find the middle of a linked list (two pointer method)
"""
