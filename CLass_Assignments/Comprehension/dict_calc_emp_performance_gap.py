# Each employee has a tuple containing (actual sales, target sales). Include only employees who missed their targets and store the shortfall for each.
# Input:  {'Amit': (45000, 50000), 'Neha': (62000, 60000), 'Priya': (38000, 50000), 'John': (50000, 50000)}
# Output: {'Amit': 5000, 'Priya': 12000}

input = {'Amit': (45000, 50000), 'Neha': (62000, 60000), 'Priya': (38000, 50000), 'John': (50000, 50000)}
output = {m: n[1]-n[0] for m,n in input.items() if n[1]>n[0] }
print (output)