# Replace every negative number with 0. Keep all other numbers unchanged.
# Input:  [10, -5, 20, -8, 0, 15]
# Output: [10, 0, 20, 0, 0, 15]


input = [10, -5, 20, -8, 0, 15]

output = list(map(lambda i: 0 if i<0 else i, input))

print(output)

