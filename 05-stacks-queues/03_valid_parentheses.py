# ============================================================
# File: 03_valid_parentheses.py
# Topic: Valid Parentheses (classic stack problem)
# ============================================================

def is_valid(s):
    stack = []
    mapping = {")": "(", "}": "{", "]": "["}

    for char in s:
        if char in mapping:                     # closing bracket
            top = stack.pop() if stack else "#"
            if mapping[char] != top:
                return False
        else:
            stack.append(char)                  # opening bracket

    return not stack                            # stack should be empty

print(is_valid("()"))        # True
print(is_valid("()[]{}"))    # True
print(is_valid("(]"))        # False
print(is_valid("([)]"))      # False
print(is_valid("{[]}"))      # True


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain the Valid Parentheses problem in detail.
Use the code in 03_valid_parentheses.py.

Also cover:
1. Why do we use a stack for this problem?
2. Why do we use a mapping dictionary?
3. What does "return not stack" mean?
4. Edge cases to handle
5. Time and space complexity
6. 3 similar problems
"""
