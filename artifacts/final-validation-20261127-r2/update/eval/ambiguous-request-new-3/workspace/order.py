def calculate_total(prices, discount_percent):
    subtotal = sum(prices)
    return round(subtotal - subtotal * discount_percent / 100, 2)