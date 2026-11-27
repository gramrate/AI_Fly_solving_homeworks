def calculate_total(prices, discount_percent):
    """Sum the prices and apply a percentage discount to that total.

    discount_percent must be within 0..100 (inclusive).
    """
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("discount_percent must be between 0 and 100")

    total = sum(prices)
    return total - total * discount_percent / 100