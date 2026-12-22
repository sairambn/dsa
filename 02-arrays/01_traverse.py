# ============================================================
# File: 01_traverse.py
# Topic: How to traverse (go through) an array
# ============================================================

arr = [5, 2, 9, 1, 7]

# Method 1 - using index
for i in range(len(arr)):
    print("Index:", i, "Value:", arr[i])

print("-")

# Method 2 - direct values
for value in arr:
    print(value)

# -------------------- Practice Exercise --------------------
# Print only the even numbers from the array


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am learning DSA with Python.
Explain how array traversal works using the code in 01_traverse.py.

Also explain:
1. Difference between for i in range(len(arr)) and for value in arr
2. When should I use index and when should I use direct value?
3. Give 3 practice problems on array traversal
4. Time complexity of traversing an array
"""
