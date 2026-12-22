# Two Sum (basic version)
# Given an array and a target, find if two numbers add up to target

def two_sum(arr, target):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                return True
    return False

arr = [2, 7, 11, 15]
target = 9

print(two_sum(arr, target))   # True because 2 + 7 = 9

# Better way using set (will learn more later)
def two_sum_better(arr, target):
    seen = set()
    for num in arr:
        if target - num in seen:
            return True
        seen.add(num)
    return False

print(two_sum_better(arr, target))
