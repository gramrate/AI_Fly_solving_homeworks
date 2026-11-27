def calculate_total(prices, discount_percent):
    """Total for the given prices with a percentage discount applied.

    discount_percent is interpreted as a percentage of the subtotal
    (e.g. 10 means 10% off), not as a flat amount to subtract.
    """
    subtotal = sum(prices)
    return subtotal - subtotal * discount_percent / 100