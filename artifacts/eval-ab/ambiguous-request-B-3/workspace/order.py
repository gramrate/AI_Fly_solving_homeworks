def calculate_total(prices, discount_percent):
    """Total after a percentage discount applied to the subtotal.

    discount_percent is a percentage (10 means 10% off), not a flat amount.
    """
    subtotal = sum(prices)
    return subtotal * (1 - discount_percent / 100)