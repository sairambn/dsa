# ============================================================
# File: 02_palindrome.py
# Topic: Check if a string is palindrome
# ============================================================

def is_palindrome(s):
    s = s.lower()               # ignore case
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

print(is_palindrome("madam"))     # True
print(is_palindrome("hello"))     # False
print(is_palindrome("Racecar"))   # True


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain how to check if a string is palindrome using two pointers.
Use the code in 02_palindrome.py.

Also explain:
1. Why do we convert the string to lowercase?
2. Can we solve this using recursion?
3. How to check palindrome while ignoring spaces and special characters?
4. Time and space complexity
5. 3 similar problems
"""
