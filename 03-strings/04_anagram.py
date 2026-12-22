# ============================================================
# File: 04_anagram.py
# Topic: Check if two strings are anagrams
# ============================================================

def is_anagram(s1, s2):
    if len(s1) != len(s2):
        return False

    return sorted(s1) == sorted(s2)

print(is_anagram("listen", "silent"))   # True
print(is_anagram("hello", "world"))     # False


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain how to check if two strings are anagrams.
Use the code in 04_anagram.py.

Also explain:
1. Why do we first check the length?
2. Is sorting the best approach? What is a better approach using dictionary?
3. Time complexity of both approaches
4. Give the full dictionary based solution
5. 3 related interview questions
"""
