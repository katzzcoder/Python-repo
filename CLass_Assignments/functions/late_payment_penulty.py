# Add a penalty of 100 to each outstanding bill above 1000.
# Keep bills of 1000 or less unchanged.
# Input:  [500, 1500, 1000, 2200, 800]
# Output: [500, 1600, 1000, 2300, 800]

final_cost =[]
def late_payment_penulty(payemnt_cost):
    for c in payemnt_cost:
        if c >1000:
           uc = c+100
           final_cost.append(uc)
        else:
           final_cost.append(c) 
    return final_cost
late_payment_penulty( [500, 1500, 1000, 2200, 800]) 
print(final_cost)

