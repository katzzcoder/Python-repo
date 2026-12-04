# Create a generator that generates the first n Fibonacci numbers, starting with 0 and 1.
# Input: n = 8
# Expected output: 0, 1, 1, 2, 3, 5, 8, 13

n = 10
output = (i for i in range(0,n) if i+i+1==i+3)
print(output)
for o in output:
    print(o)