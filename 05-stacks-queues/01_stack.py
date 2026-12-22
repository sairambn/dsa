# ============================================================
# File: 01_stack.py
# Topic: Stack implementation using Python list
# ============================================================

class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

s = Stack()
s.push(10)
s.push(20)
s.push(30)

print("Top:", s.peek())
print("Popped:", s.pop())
print("Size:", s.size())


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain Stack data structure using the code in 01_stack.py.

Also cover:
1. What is LIFO?
2. Real life examples of stack
3. Time complexity of push, pop, peek
4. Common interview problems that use stack
5. Difference between stack and array
"""
