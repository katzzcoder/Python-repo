# Employees receive 500 extra if they work more than 8 hours.
# For each employee, return 500 if eligible, otherwise return 0.
# Input:  [7, 9, 8, 12, 6, 10]
# Output: [0, 500, 0, 500, 0, 500]

input = [7, 9, 8, 12, 6, 10]
output = list(map(lambda i: 500 if i>8 else 0, input))

print(output)