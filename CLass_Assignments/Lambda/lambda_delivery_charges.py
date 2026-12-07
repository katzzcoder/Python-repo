# Add a delivery charge of 50 to each order costing less than 500.
# For orders costing 500 or more, keep the original amount.
# Input:  [200, 500, 350, 800, 100]
# Output: [250, 500, 400, 800, 150]

input = [200, 500, 350, 800, 100]

output = list(map(lambda i: i+50 if i<500 else i, input))

print(output)  