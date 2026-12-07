# Increase every employee's salary by 15%. Return the updated
# list of salaries.
# Input:  [20000, 30000, 45000, 50000]
# Output: [23000, 34500, 51750, 57500]
input = [20000, 30000, 45000, 50000]

output = list(map(lambda i: i+i*15/100, input))

print(output)
