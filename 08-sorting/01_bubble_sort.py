# ============================================================
# File: 01_bubble_sort.py
# Topic: Bubble Sort
# ============================================================

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

arr = [64, 34, 25, 12, 22, 11, 90]
print(bubble_sort(arr))


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain Bubble Sort in simple language.
Use the code in 01_bubble_sort.py.

Also cover:
1. Why is it called Bubble Sort?
2. How many comparisons happen in worst case?
3. Time complexity (best, average, worst)
4. Space complexity
5. How can we optimize bubble sort (early stopping)?
6. Is bubble sort used in real world? Why or why not?
"""
