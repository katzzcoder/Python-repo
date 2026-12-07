# Positive amounts are deposits, negative amounts are withdrawals,
# and zero means no transaction. Return the total of deposits only.
# Input:  [1000, -500, 2000, -300, 1500, 0]
# Output: 4500

from functools import reduce


result = reduce(lambda total, number: total + number if number>0 else total, [1000, -500, 2000, -300, 1500, 0])
print(result) 
