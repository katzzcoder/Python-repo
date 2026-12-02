prices = [500, 1200, 800, 2500, 3000, 900]
res =[]
def calculate_discount(prices):
    for p in prices:
        print(p)
        if p > 1000:
            discount_price =p -  (p * (10/100))
            print(discount_price)
            return res.append()
result = calculate_discount(prices)  # 10% discount for prices above 1000
print(result)