# Create a generator that accepts n and generates all odd numbers from 1 to n (inclusive).
# Input: n = 10
# Expected output: 1, 3, 5, 7, 9

n = 10
output = (i for i in range(0,n) if i%2==1)
print(output)
for o in output:
    print(o)