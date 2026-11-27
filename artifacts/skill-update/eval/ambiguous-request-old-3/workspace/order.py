def calculate_total(prices, discount_percent):
    """Total price after a percentage discount.

    discount_percent is a percentage of the subtotal, e.g. 10 means 10% off.
    """
    subtotal = sum(prices)
    return subtotal - subtotal * discount_percent / 100