# Loops and Functions

# for loop
for i in range(5):
    print(i)

# while loop
count = 0
while count < 3:
    print("count:", count)
    count += 1

# Simple function
def add(a, b):
    return a + b

print(add(5, 7))

# Function with list
def find_max(arr):
    if not arr:
        return None
    max_val = arr[0]
    for num in arr:
        if num > max_val:
            max_val = num
    return max_val

print(find_max([3, 9, 1, 7, 4]))

# Exercise:
# Write a function that takes a list and returns the sum of even numbers only
