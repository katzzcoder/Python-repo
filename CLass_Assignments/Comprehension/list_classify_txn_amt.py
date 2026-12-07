# Assign 'Credit' for positive amounts, 'Debit' for negative amounts and 'No Transaction' for zero.
# Input:  [500, -200, 0, 1500, -750, 0]
# Output: ['Credit', 'Debit', 'No Transaction', 'Credit', 'Debit', 'No Transaction']

input=  [500, -200, 0, 1500, -750, 0]
output = ['Credit' if i>0 else 'Debit' if i<0 else 'No Transaction' for i in input ]
print(output)
