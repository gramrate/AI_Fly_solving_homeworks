def calculate_total(prices, discount_percent):
    """Return the order total with the discount treated as a percentage.

    The discount is applied to the sum of all prices, so a discount of 10
    means 10% off, not a flat 10 units off the total.
    """
    total = sum(prices)
    return total * (1 - discount_percent / 100.0)