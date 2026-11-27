def calculate_total(prices, discount_percent):
    if not isinstance(discount_percent, (int, float)) or isinstance(discount_percent, bool):
        raise TypeError("discount_percent must be a number")
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    return sum(prices) * (1 - discount_percent / 100)