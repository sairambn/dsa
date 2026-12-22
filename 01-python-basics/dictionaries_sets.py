# ============================================================
# File: dictionaries_sets.py
# Topic: Dictionaries and Sets (very useful in DSA)
# ============================================================

# Dictionary stores key-value pairs
student = {
    "name": "Sairam",
    "age": 25,
    "marks": 88
}

print(student["name"])
print(student.get("age"))

student["city"] = "Chennai"     # adding new key
print(student)

# Set stores unique values only
nums = {1, 2, 2, 3, 4, 4}
print(nums)                     # {1, 2, 3, 4}

nums.add(5)
print(3 in nums)                # True

# -------------------- Practice Exercise --------------------
# Create a dictionary of 3 students and their marks
# Print the student with highest marks


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am a beginner in DSA using Python.
Explain dictionaries and sets from the code in dictionaries_sets.py.

Also explain:
1. When should I use a dictionary in DSA problems?
2. When should I use a set?
3. Time complexity of lookup in dict and set
4. Give 4 common DSA problems that use dictionary or set
5. Difference between list and set
"""
