# ============================================================
# File: 01_fibonacci_dp.py
# Topic: Fibonacci using Memoization (Top-down DP)
# ============================================================

def fib(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n

    memo[n] = fib(n - 1, memo) + fib(n - 2, memo)
    return memo[n]

print(fib(10))
print(fib(20))


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain Dynamic Programming using the Fibonacci example with memoization.
Use the code in 01_fibonacci_dp.py.

Also explain:
1. What is overlapping subproblems?
2. What is memoization?
3. Difference between recursion and DP
4. Time complexity of this approach vs naive recursion
5. Bottom-up (tabulation) approach for Fibonacci
"""
