# ============================================================
# File: 02_queue.py
# Topic: Queue implementation using Python list
# ============================================================

class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.pop(0)

    def front(self):
        if self.is_empty():
            return None
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print("Front:", q.front())
print("Dequeued:", q.dequeue())
print("Size:", q.size())


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain Queue data structure using the code in 02_queue.py.

Also explain:
1. What is FIFO?
2. Real life examples of queue
3. Why is pop(0) slower than pop()?
4. Better way to implement queue in Python (using collections.deque)
5. Common problems that use queue (BFS etc.)
"""
