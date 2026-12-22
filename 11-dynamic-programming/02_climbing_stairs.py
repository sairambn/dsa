# ============================================================
# File: 02_climbing_stairs.py
# Topic: Climbing Stairs (classic DP problem)
# ============================================================

def climb_stairs(n):
    if n <= 2:
        return n

    dp = [0] * (n + 1)
    dp[1] = 1
    dp[2] = 2

    for i in range(3, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]

print(climb_stairs(5))   # 8
print(climb_stairs(3))   # 3


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain the Climbing Stairs problem using Dynamic Programming.
Use the code in 02_climbing_stairs.py.

Also cover:
1. Why is this a DP problem?
2. How did we form the recurrence relation?
3. Time and space complexity
4. How to optimize space to O(1)?
5. 3 similar DP problems for beginners
"""
