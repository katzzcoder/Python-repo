# Return only the stock quantities that are greater than zero.
# Input:  [0, 15, 0, 8, 20, 0]
# Output: [15, 8, 20]

final_list =[]
def available_products(product_list):
    for p in product_list:
        if p >0:
            final_list.append(p)
    return final_list        
available_products([0, 15, 0, 8, 20, 0]) 
print(final_list)

