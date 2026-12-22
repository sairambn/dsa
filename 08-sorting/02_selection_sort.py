# ============================================================
# File: 02_selection_sort.py
# Topic: Selection Sort
# ============================================================

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

arr = [64, 25, 12, 22, 11]
print(selection_sort(arr))


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain Selection Sort step by step.
Use the code in 02_selection_sort.py.

Also explain:
1. How does selection sort work in simple words?
2. Number of swaps compared to bubble sort
3. Time and space complexity
4. Difference between selection sort and bubble sort
5. When is selection sort useful?
"""
