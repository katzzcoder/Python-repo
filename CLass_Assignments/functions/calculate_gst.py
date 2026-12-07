# Add 18% GST to every product price and return the final prices.
# Input:  [100, 500, 1000, 2000]
# Output: [118, 590, 1180, 2360]

updated_price =[]
def calculate_gst(price):
    for s in price:
        us = s*18/100+s
        updated_price.append(us)
    return updated_price
calculate_gst([100, 500, 1000, 2000]) 
print(updated_price)

