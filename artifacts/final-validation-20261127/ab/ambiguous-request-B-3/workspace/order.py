def calculate_total(prices, discount_percent):
    """Total of prices with a percentage discount applied to the subtotal.

    discount_percent is a percentage (e.g. 10 means 10% off), not an amount,
    and is clamped to the 0..100 range.
    """
    subtotal = sum(prices)
    percent = min(max(discount_percent, 0), 100)
    return subtotal * (100 - percent) / 100