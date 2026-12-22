# ============================================================
# File: 03_frequency.py
# Topic: Count frequency of each character
# ============================================================

def char_frequency(s):
    freq = {}
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    return freq

print(char_frequency("programming"))


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain character frequency counting using dictionary.
Use the code in 03_frequency.py.

Also cover:
1. Why is dictionary perfect for this problem?
2. How to find the character with highest frequency?
3. How to find the first non-repeating character?
4. Time and space complexity
5. 4 problems that use frequency counting
"""
