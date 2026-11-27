def calculate_total(prices, discount_percent):
    subtotal = sum(prices)
    return subtotal * (100 - discount_percent) / 100