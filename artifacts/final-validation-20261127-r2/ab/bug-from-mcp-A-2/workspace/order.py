def calculate_total(prices, discount_percent):
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    total = sum(prices)
    return round(total * (100 - discount_percent) / 100, 2)