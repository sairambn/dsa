# Big O Notation - Simple Introduction

# Big O tells us how the running time grows when input size increases.

# O(1) - Constant time
def get_first(arr):
    return arr[0]           # always same time

# O(n) - Linear time
def print_all(arr):
    for item in arr:        # time grows with size of arr
        print(item)

# O(n²) - Quadratic time
def print_pairs(arr):
    for i in arr:
        for j in arr:       # nested loop
            print(i, j)

# Rule of thumb:
# - Single loop → usually O(n)
# - Nested loops → usually O(n²)
# - Dividing problem in half each time → O(log n)

print("Just understand the idea for now. We will see more examples later.")
