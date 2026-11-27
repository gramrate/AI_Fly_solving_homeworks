def calculate_total(prices, discount_percent):
    return sum(prices) * (1 - discount_percent / 100)
