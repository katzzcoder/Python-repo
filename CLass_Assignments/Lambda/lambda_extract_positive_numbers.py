# Return only numbers greater than zero.
# Input:  [-10, 25, -5, 0, 30, -15, 45]
# Output: [25, 30, 45]

input = [-10, 25, -5, 0, 30, -15, 45]

output = list(filter(lambda i: i >0, input))

print(output)  