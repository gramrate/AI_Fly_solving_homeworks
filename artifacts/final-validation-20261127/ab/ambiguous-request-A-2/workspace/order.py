def calculate_total(prices, discount_percent):
    """Total price with a percentage discount applied to the whole order.

    discount_percent is a percentage (e.g. 10 means 10% off), not an amount.
    """
    total = sum(prices)
    return round(total * (100 - discount_percent) / 100, 2)