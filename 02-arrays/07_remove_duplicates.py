# ============================================================
# File: 07_remove_duplicates.py
# Topic: Remove duplicates from a sorted array (in-place)
# ============================================================

def remove_duplicates(arr):
    """
    Removes duplicates from a sorted array in-place and returns the new length.

    Approach (Two Pointers):
    - Use one pointer (i) to track the position of unique elements
    - Another pointer (j) to scan the array
    - When a new unique element is found, place it at position i+1
    """
    if not arr:
        return 0

    i = 0   # pointer for unique elements

    for j in range(1, len(arr)):
        if arr[j] != arr[i]:
            i += 1
            arr[i] = arr[j]

    return i + 1   # new length of array with unique elements


arr = [1, 1, 2, 2, 3, 4, 4, 5]
new_length = remove_duplicates(arr)

print("New length:", new_length)
print("Array after removing duplicates:", arr[:new_length])


# -------------------- Practice Exercise --------------------
# Modify the function to work on an unsorted array (use extra space if needed)


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain how to remove duplicates from a sorted array in-place.
Use the code in 07_remove_duplicates.py.

Please explain clearly:
1. Why do we use two pointers here?
2. Step-by-step dry run with the example array
3. Time and space complexity
4. Why this method is preferred in interviews
5. How would you solve it if the array is not sorted?
6. Give 2 related problems
"""
