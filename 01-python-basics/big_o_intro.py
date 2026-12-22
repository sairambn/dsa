# ============================================================
# File: big_o_intro.py
# Topic: Introduction to Big O Notation
# ============================================================

# Big O tells us how the running time grows when input size increases.

# O(1) - Constant time
def get_first(arr):
    return arr[0]           # always takes same time, no matter the size

# O(n) - Linear time
def print_all(arr):
    for item in arr:        # time grows linearly with size of arr
        print(item)

# O(n²) - Quadratic time
def print_pairs(arr):
    for i in arr:
        for j in arr:       # nested loop → n * n operations
            print(i, j)

# Simple rule of thumb:
# - Single loop → usually O(n)
# - Nested loops → usually O(n²)
# - Dividing problem in half each time → O(log n)

print("Just understand the idea for now. We will see more examples later.")


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am a complete beginner learning DSA.
Explain Big O notation in the simplest possible way using the examples in big_o_intro.py.

Also cover:
1. What does O(1), O(n), O(n²), O(log n) mean in simple words?
2. Why do we care about Big O in interviews?
3. Give real life examples of each complexity
4. How to find Big O of a code by looking at loops
5. Common mistakes beginners make while calculating time complexity
"""
