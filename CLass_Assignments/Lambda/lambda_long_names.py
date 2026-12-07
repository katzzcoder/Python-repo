# Return only names containing more than five characters.
# Input:  ['Amit', 'Priyanka', 'Rahul', 'Sneha', 'Anjali']
# Output: ['Priyanka', 'Anjali']

input = ['Amit', 'Priyanka', 'Rahul', 'Sneha', 'Anjali']

output = list(filter(lambda i: len(i) >5, input))

print(output)  