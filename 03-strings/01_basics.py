# ============================================================
# File: 01_basics.py
# Topic: Basic string operations
# ============================================================

s = "hello world"

print(s[0])                 # first character
print(s[-1])                # last character
print(s[0:5])               # slicing
print(s.upper())            # convert to uppercase
print(s.lower())            # convert to lowercase
print(s.replace("world", "python"))
print(len(s))

# Loop through characters
for ch in s:
    print(ch, end=" ")
print()


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain basic string operations in Python for a DSA beginner.
Use the code in 01_basics.py as reference.

Also cover:
1. Are strings mutable or immutable in Python?
2. Common string methods used in interviews
3. How to reverse a string in Python
4. 4 practice problems on strings for beginners
"""
