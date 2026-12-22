# ============================================================
# File: 01_linear_search.py
# Topic: Linear Search
# ============================================================

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

arr = [4, 2, 7, 1, 9, 3]
print(linear_search(arr, 7))    # 2
print(linear_search(arr, 10))   # -1


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain Linear Search in simple language.
Use the code in 01_linear_search.py.

Also cover:
1. Best case, average case and worst case time complexity
2. When should we use linear search?
3. How to modify it to return all indices of the target
4. Difference between linear search and binary search
"""
