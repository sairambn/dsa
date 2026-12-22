# Lists are the most used structure in DSA

nums = [10, 20, 30, 40, 50]

print(nums[0])        # first element
print(nums[-1])       # last element
print(nums[1:4])      # slicing

# Common operations
nums.append(60)       # add at end
nums.insert(0, 5)     # insert at index
nums.pop()            # remove last
nums.remove(20)       # remove by value

print(len(nums))
print(30 in nums)     # check existence

# Looping through list
for num in nums:
    print(num)

# Exercise:
# Create a list of 5 numbers
# Print the sum of all numbers
# Print the largest number
