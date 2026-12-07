# Accept a list of product prices and return the total bill amount.
# Input:  [250, 400, 150, 700]
# Output: 1500
from functools import reduce
result = reduce(lambda total, price: total + price , [250, 400, 150, 700])
print(result) 

    