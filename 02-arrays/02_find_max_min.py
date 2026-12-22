# Find maximum and minimum in an array

def find_max_min(arr):
    if not arr:
        return None, None

    max_val = arr[0]
    min_val = arr[0]

    for num in arr:
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num

    return max_val, min_val

arr = [12, 45, 2, 67, 34, 9]
max_num, min_num = find_max_min(arr)

print("Maximum:", max_num)
print("Minimum:", min_num)

# Exercise:
# Modify the function to also return the second largest number
