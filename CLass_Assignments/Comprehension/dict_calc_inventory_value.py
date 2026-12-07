# Each product has a tuple containing (unit price, quantity). Calculate total inventory value for each product, excluding products with zero quantity.
# Input:  {'Pen': (10, 50), 'Book': (80, 12), 'Bag': (600, 0), 'Pencil': (5, 100)}
# Output: {'Pen': 500, 'Book': 960, 'Pencil': 500}

input = {'Pen': (10, 50), 'Book': (80, 12), 'Bag': (600, 0), 'Pencil': (5, 100)}
output = {m: n[0]*n[1] for m,n in input.items() if n[1]!=0 }
print (output)