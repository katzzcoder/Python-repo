# Accept a list of product prices and return the highest price.
# Input:  [450, 1200, 750, 2500, 900]
# Output: 2500


def highest_product_price(products):
    highest = 0
    for p in products:
        if p>highest:
            highest = p
    return highest
print(highest_product_price([450, 1200, 750, 2500, 900]))




