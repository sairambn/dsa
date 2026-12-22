# ============================================================
# File: 02_find_max_min.py
# Topic: Find maximum and minimum in an array
# ============================================================

def find_max_min(arr):
    if not arr:                     # edge case: empty array
        return None, None

    max_val = arr[0]
    min_val = arr[0]

    for num in arr:
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num

    return max_val, min_val

arr = [12, 45, 2, 67, 34, 9]
max_num, min_num = find_max_min(arr)

print("Maximum:", max_num)
print("Minimum:", min_num)

# -------------------- Practice Exercise --------------------
# Modify the function to also return the second largest number


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am a beginner in DSA.
Explain the find_max_min function step by step.

Also cover:
1. Why do we initialize max and min with arr[0]?
2. What happens if the array is empty?
3. How to find second largest element?
4. Time and space complexity of this approach
5. Give 3 variations of this problem
"""
