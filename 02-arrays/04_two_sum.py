# ============================================================
# File: 04_two_sum.py
# Topic: Two Sum problem (very common interview question)
# ============================================================

# Brute force approach (O(n²))
def two_sum(arr, target):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                return True
    return False

arr = [2, 7, 11, 15]
target = 9

print(two_sum(arr, target))   # True because 2 + 7 = 9

# Better approach using set (O(n))
def two_sum_better(arr, target):
    seen = set()
    for num in arr:
        if target - num in seen:
            return True
        seen.add(num)
    return False

print(two_sum_better(arr, target))


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am learning DSA. Explain the Two Sum problem from 04_two_sum.py.

Please cover:
1. Why is the brute force approach slow?
2. How does the set approach work?
3. Time and space complexity of both methods
4. What if the array has duplicates?
5. Give the full solution that returns the indices instead of True/False
6. 3 similar problems that use the same idea
"""
