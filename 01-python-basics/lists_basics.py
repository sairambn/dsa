# ============================================================
# File: lists_basics.py
# Topic: Lists in Python (we use lists as arrays in DSA)
# ============================================================

nums = [10, 20, 30, 40, 50]

print(nums[0])      # first element
print(nums[-1])     # last element (negative indexing)
print(nums[1:4])    # slicing → elements from index 1 to 3

# Common list operations
nums.append(60)         # add element at the end
nums.insert(0, 5)       # insert 5 at index 0
nums.pop()              # remove last element
nums.remove(20)         # remove the value 20

print(len(nums))        # length of list
print(30 in nums)       # check if 30 exists in list

# Looping through list
for num in nums:
    print(num)

# -------------------- Practice Exercise --------------------
# Create a list of 5 numbers
# Print the sum of all numbers
# Print the largest number


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am a beginner learning DSA with Python.
Explain the code in lists_basics.py in simple language.

Also cover:
1. Difference between append() and insert()
2. What is negative indexing?
3. How does the 'in' operator work?
4. Give 4 practice problems on lists that are useful for DSA.
5. Time complexity of common list operations (append, insert, remove, access).
"""
