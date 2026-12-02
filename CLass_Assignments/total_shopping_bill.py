# Accept a list of product prices and return the total bill amount.
# Input:  [250, 400, 150, 700]
# Output: 1500

def total_shopping_bill(amts):
    total = 0
    for a in amts:
     total = total+a
    return total
print(total_shopping_bill([250, 400, 150, 700]))

    