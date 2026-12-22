# Dictionaries and Sets

# Dictionary (key-value pairs)
student = {
    "name": "Sairam",
    "age": 25,
    "marks": 88
}

print(student["name"])
print(student.get("age"))

student["city"] = "Chennai"
print(student)

# Set (unique values)
nums = {1, 2, 2, 3, 4, 4}
print(nums)             # {1, 2, 3, 4}

nums.add(5)
print(3 in nums)

# Exercise:
# Create a dictionary of 3 students and their marks
# Print the student with highest marks
