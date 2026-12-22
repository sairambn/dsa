# ============================================================
# File: 03_reverse_array.py
# Topic: Reverse an array in place using two pointers
# ============================================================

def reverse_array(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        # swap the elements
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

    return arr

arr = [1, 2, 3, 4, 5]
print("Original:", arr)
print("Reversed:", reverse_array(arr))

# -------------------- Practice Exercise --------------------
# Reverse only the first half of the array


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain the two pointer technique used in reverse_array.py in simple words.

Also explain:
1. Why do we use left and right pointers?
2. Why does the loop stop when left < right?
3. Is this approach better than using extra space? Why?
4. Time and space complexity
5. Give 3 more problems that can be solved using two pointers
"""
