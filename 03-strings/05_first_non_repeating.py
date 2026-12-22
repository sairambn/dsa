# ============================================================
# File: 05_first_non_repeating.py
# Topic: Find the first non-repeating character in a string
# ============================================================

def first_non_repeating_char(s):
    """
    Returns the first character that appears only once in the string.
    If no such character exists, returns None.

    Approach:
    1. Count frequency of every character using a dictionary
    2. Traverse the string again and return the first character whose frequency is 1
    """
    freq = {}

    # Count frequency of each character
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    # Find the first character with frequency 1
    for ch in s:
        if freq[ch] == 1:
            return ch

    return None


print(first_non_repeating_char("swiss"))        # w
print(first_non_repeating_char("programming"))  # p
print(first_non_repeating_char("aabbcc"))       # None


# -------------------- Practice Exercise --------------------
# Solve the same problem without using extra space (only if string contains lowercase letters)


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain how to find the first non-repeating character in a string.
Use the code in 05_first_non_repeating.py.

Also explain:
1. Why do we need two passes over the string?
2. Time and space complexity
3. Can we solve it using OrderedDict or other methods?
4. What if the string is very large?
5. Common interview variations of this problem
6. Dry run the example "swiss" step by step
"""
