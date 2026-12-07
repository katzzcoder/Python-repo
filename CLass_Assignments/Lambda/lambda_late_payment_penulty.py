# Add a penalty of 100 to each outstanding bill above 1000.
# Keep bills of 1000 or less unchanged.
# Input:  [500, 1500, 1000, 2200, 800]
# Output: [500, 1600, 1000, 2300, 800]

input =  [500, 1500, 1000, 2200, 800]

output = list(map(lambda i: i+100 if i>1000 else i, input))

print(output)  