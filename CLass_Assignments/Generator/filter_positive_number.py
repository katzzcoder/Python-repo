# Create a generator that accepts a list and generates only strictly positive numbers.
# Input: numbers = [10, -5, 0, 20, -8, 15, -3]
# Expected output: 10, 20, 15

numbers = [10, -5, 0, 20, -8, 15, -3]

output = (i for i in numbers if i>0 )
for o in output:
    print(o)
