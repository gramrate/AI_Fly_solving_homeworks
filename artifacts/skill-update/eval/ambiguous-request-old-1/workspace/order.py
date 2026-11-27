def calculate_total(prices, discount_percent):
    """Total of prices with a percentage discount applied.

    discount_percent is a percentage of the subtotal (10 means 10% off),
    not a flat amount subtracted from it.
    """
    subtotal = sum(prices)
    return subtotal * (1 - discount_percent / 100)