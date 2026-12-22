# Prefix Sum - useful technique

def prefix_sum(arr):
    n = len(arr)
    prefix = [0] * n
    prefix[0] = arr[0]

    for i in range(1, n):
        prefix[i] = prefix[i-1] + arr[i]

    return prefix

arr = [2, 4, 6, 8, 10]
print("Array:", arr)
print("Prefix:", prefix_sum(arr))

# Now range sum becomes fast
# sum from index 1 to 3 = prefix[3] - prefix[0]
