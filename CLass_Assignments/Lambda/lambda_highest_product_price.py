# Accept a list of product prices and return the highest price.
# Input:  [450, 1200, 750, 2500, 900]
# Output: 2500


from functools import reduce
result = reduce(lambda highest, price: price if price>highest else highest, [450, 1200, 750, 2500, 900],0)

print(result) 