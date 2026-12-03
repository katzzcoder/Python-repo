# Create a dictionary containing each unique character and its frequency in the given word.
# Input:  'banana'
# Output: {'b': 1, 'a': 3, 'n': 2}
# Note: Dictionary key order may vary.

input = 'banana'
output = {i:input.count(i) for i in input}
print (output)