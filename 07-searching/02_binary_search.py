# ============================================================
# File: 02_binary_search.py
# Topic: Binary Search (very important)
# ============================================================

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

arr = [1, 3, 5, 7, 9, 11, 13]
print(binary_search(arr, 7))    # 3
print(binary_search(arr, 10))   # -1


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain Binary Search step by step.
Use the code in 02_binary_search.py.

Also explain:
1. Why does the array need to be sorted?
2. How does the search space reduce in every step?
3. Time complexity and why it is O(log n)
4. Common mistakes while writing binary search
5. How to write recursive binary search
6. 3 problems that can be solved using binary search
"""
