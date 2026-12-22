# ============================================================
# File: 01_factorial.py
# Topic: Factorial using Recursion
# ============================================================

def factorial(n):
    if n == 0 or n == 1:            # base case
        return 1
    return n * factorial(n - 1)     # recursive case

print(factorial(5))   # 120
print(factorial(0))   # 1


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain recursion using the factorial example.
Use the code in 01_factorial.py.

Also explain:
1. What is base case and why is it important?
2. What is recursive case?
3. How does the call stack work in recursion?
4. Draw the recursive tree for factorial(4)
5. Difference between recursion and iteration
6. When should we avoid recursion?
"""
