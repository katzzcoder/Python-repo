# Create a generator that accepts a number and generates its first 10 multiples.
# Input: n = 5
# Expected output: 5, 10, 15, 20, 25, 30, 35, 40, 45, 50


n = 5
output = (i*n for i in range(1,11) )
print(output)
for o in output:
    print(o)
