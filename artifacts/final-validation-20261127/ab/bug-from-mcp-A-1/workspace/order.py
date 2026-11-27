def calculate_total(prices, discount_percent):
    """Total for the given prices with a percentage discount applied.

    discount_percent is a percentage (0-100) of the sum of prices.
    """
    if not 0 <= discount_percent <= 100:
        raise ValueError(
            "discount_percent must be between 0 and 100, got %r" % (discount_percent,)
        )
    total = sum(prices)
    return total - total * discount_percent / 100