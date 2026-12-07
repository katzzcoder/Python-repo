# Return 'Pass' for marks of 40 or above and 'Fail' otherwise.
# Input:  [35, 67, 28, 90, 40, 55]
# Output: ['Fail', 'Pass', 'Fail', 'Pass', 'Pass', 'Pass']

input =[35, 67, 28, 90, 40, 55]

output = list(map(lambda i: 'pass' if i>=40 else 'fail', input))

print(output)