# Add a delivery charge of 50 to each order costing less than 500.
# For orders costing 500 or more, keep the original amount.
# Input:  [200, 500, 350, 800, 100]
# Output: [250, 500, 400, 800, 150]

final_cost =[]
def delivery_charges(cost):
    for c in cost:
        if c <500:
           uc = c+50
           final_cost.append(uc)
        else:
           final_cost.append(c) 
    return final_cost
delivery_charges([200, 500, 350, 800, 100]) 
print(final_cost)


