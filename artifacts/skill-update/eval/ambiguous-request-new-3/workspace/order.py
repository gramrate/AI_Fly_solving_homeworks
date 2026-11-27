def calculate_total(prices, discount_percent):
    """Total of `prices` with a percentage discount applied.

    `discount_percent` is a percentage of the sum (10 means 10% off), not a
    flat amount to subtract.
    """
    total = sum(prices)
    return total - total * discount_percent / 100.0