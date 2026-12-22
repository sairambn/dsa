# ============================================================
# File: 05_delete_node.py
# Topic: Delete a node with given value
# ============================================================

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def delete_node(head, key):
    if head is None:
        return None

    # If the head itself needs to be deleted
    if head.data == key:
        return head.next

    current = head
    while current.next and current.next.data != key:
        current = current.next

    if current.next:                        # node found
        current.next = current.next.next

    return head

def print_list(head):
    current = head
    while current:
        print(current.data, end=" -> ")
        current = current.next
    print("None")

# Create list: 10 -> 20 -> 30 -> 40
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)

print("Before:")
print_list(head)

head = delete_node(head, 30)

print("After deleting 30:")
print_list(head)


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain how to delete a node from a linked list.
Use the code in 05_delete_node.py.

Also explain:
1. Why do we specially handle the case when head needs to be deleted?
2. What happens if the key is not present in the list?
3. How to delete the last node?
4. Time complexity
5. How to delete a node when only the node reference is given (not head)
"""
