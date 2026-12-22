# ============================================================
# File: 02_fibonacci.py
# Topic: Fibonacci using Recursion
# ============================================================

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

for i in range(8):
    print(fibonacci(i), end=" ")
print()


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain Fibonacci using recursion.
Use the code in 02_fibonacci.py.

Also cover:
1. Why is this approach slow for large n?
2. Draw the recursion tree for fibonacci(5)
3. How can we optimize it using memoization?
4. Time complexity of naive recursive Fibonacci
5. Iterative way to calculate Fibonacci
"""
