def calculate_total(prices, discount_percent):
    """Return the order total after applying a percentage discount.

    ``discount_percent`` is a percentage of the summed prices (0..100).
    """
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    return sum(prices) * (100 - discount_percent) / 100