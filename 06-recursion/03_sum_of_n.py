# ============================================================
# File: 03_sum_of_n.py
# Topic: Sum of first n natural numbers using recursion
# ============================================================

def sum_n(n):
    if n == 0:
        return 0
    return n + sum_n(n - 1)

print(sum_n(5))   # 15


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain this recursive sum function.
Use the code in 03_sum_of_n.py.

Also explain:
1. Trace the function calls for sum_n(4)
2. What is the base case here?
3. Can we solve this without recursion? How?
4. Time and space complexity
"""
