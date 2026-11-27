def calculate_total(prices, discount_percent):
    """Sum prices and apply a percentage discount.

    discount_percent is a percentage (0..100) subtracted from the subtotal.
    Raises ValueError for percentages outside that range.
    """
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")

    subtotal = sum(prices)
    return subtotal * (1 - discount_percent / 100)