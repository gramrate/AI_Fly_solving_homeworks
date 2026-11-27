def calculate_total(prices, discount_percent):
    """Sum prices and apply a percentage discount.

    discount_percent must be within 0..100; values outside that range
    raise ValueError.
    """
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    total = sum(prices)
    return total * (1 - discount_percent / 100)
