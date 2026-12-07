# Positive amounts are deposits, negative amounts are withdrawals,
# and zero means no transaction. Return the total of deposits only.
# Input:  [1000, -500, 2000, -300, 1500, 0]
# Output: 4500

def total_deposit_amount(amts):
    total = 0
    for a in amts:
     if a>0:
        total = total+a
    return total
print(total_deposit_amount([1000, -500, 2000, -300, 1500, 0]))
