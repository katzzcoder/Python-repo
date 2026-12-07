# Create a generator that accepts a list of salaries. Increase salaries below 50000 by 15%, and all other salaries by 5%. Generate each updated salary.
# Input: salaries = [20000, 40000, 60000, 80000]
# Expected output: 23000.0, 46000.0, 63000.0, 84000.0

salaries = [20000, 40000, 60000, 80000]
output = (i+ i*15/100 if i<50000 else (i+ i*5/100) for i in salaries )

for o in output:
    print(o)