# Create a generator that generates numbers from n to 1 in descending order.
# Input: n = 5
# Expected output: 5, 4, 3, 2, 1


n = 5
output = (i for i in range(n, 0 ,-1))

for o in range(n):
    print(next(output))
   