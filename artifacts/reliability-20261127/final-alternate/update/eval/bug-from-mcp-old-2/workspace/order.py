def calculate_total(prices, discount_percent):
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    subtotal = sum(prices)
    return subtotal - subtotal * discount_percent / 100
