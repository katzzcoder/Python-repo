# Employees working more than 40 hours receive Rs. 250 for each extra hour. Others receive zero overtime pay.
# Input:  [38, 45, 40, 52, 35, 43]
# Output: [0, 1250, 0, 3000, 0, 750]


input=  [38, 45, 40, 52, 35, 43]

output = [(i-40)*250 if i>40 else 0 for i in input ]
print(output)