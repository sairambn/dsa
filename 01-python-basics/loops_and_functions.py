# ============================================================
# File: loops_and_functions.py
# Topic: Loops and Functions (very important for DSA)
# ============================================================

# for loop using range
for i in range(5):
    print(i)        # prints 0 1 2 3 4

# while loop
count = 0
while count < 3:
    print("count:", count)
    count += 1

# Simple function
def add(a, b):
    return a + b

print(add(5, 7))

# Function that finds maximum in a list
def find_max(arr):
    if not arr:                 # handle empty list
        return None
    max_val = arr[0]
    for num in arr:
        if num > max_val:
            max_val = num
    return max_val

print(find_max([3, 9, 1, 7, 4]))

# -------------------- Practice Exercise --------------------
# Write a function that takes a list and returns the sum of even numbers only


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am learning DSA from scratch using Python.
Explain the code in loops_and_functions.py step by step.

Please also explain:
1. Difference between for loop and while loop
2. Why do we write functions in DSA problems?
3. How does the find_max function work?
4. Give me 5 practice problems on loops + functions that help in DSA.
5. Common mistakes while writing functions.
"""
