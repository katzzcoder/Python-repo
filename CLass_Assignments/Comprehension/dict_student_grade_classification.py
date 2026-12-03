# Assign 'Distinction' for marks >= 75, 'Pass' for marks >= 40 but below 75, and 'Fail' otherwise.
# Input:  {'Amit': 78, 'Neha': 39, 'Priya': 65, 'John': 75, 'Riya': 40}
# Output: {'Amit': 'Distinction', 'Neha': 'Fail', 'Priya': 'Pass', 'John': 'Distinction', 'Riya': 'Pass'}

input = {'Amit': 78, 'Neha': 39, 'Priya': 65, 'John': 75, 'Riya': 40}
output = {m: 'Distinction' if n>=75 else 'pass' if n>=40 else 'fail' for m,n in input.items() }
print (output)