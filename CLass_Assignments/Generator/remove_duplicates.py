# Create a generator that generates only unique numbers while maintaining their original order.
# Input: numbers = [10, 20, 10, 30, 20, 40, 30, 50]
# Expected output: 10, 20, 30, 40, 50

numbers = [10, 20, 10, 30, 20, 40, 30, 50]
output = (i for i in numbers if i%2==1)
print(output)
for o in output:
    print(o)