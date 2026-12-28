def calculate_price(price, discount):
    savings = price * (discount / 100.0)
    result = price - savings
    return result

print (calculate_price (30000, 15.5))