# Add 18% GST to every product price and return the final prices.
# Input:  [100, 500, 1000, 2000]
# Output: [118, 590, 1180, 2360]

input = [100, 500, 1000, 2000]

output = list(map(lambda i: i*18/100 +i, input))

print(output)  
