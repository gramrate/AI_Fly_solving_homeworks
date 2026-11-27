def calculate_total(prices, discount_percent):
    """Sum of prices with a percentage discount applied.

    The discount is a percentage of the subtotal, not a fixed amount.
    Percentages outside the inclusive 0..100 range are rejected.
    """
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("discount_percent must be between 0 and 100")
    subtotal = sum(prices)
    return subtotal * (1 - discount_percent / 100.0)