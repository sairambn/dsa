# ============================================================
# File: 03_insertion_sort.py
# Topic: Insertion Sort
# ============================================================

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

arr = [12, 11, 13, 5, 6]
print(insertion_sort(arr))


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain Insertion Sort in simple language.
Use the code in 03_insertion_sort.py.

Also cover:
1. Real life example of insertion sort (like sorting cards)
2. Best case and worst case time complexity
3. Why is it efficient for nearly sorted arrays?
4. Difference between insertion sort and selection sort
5. Space complexity
"""
