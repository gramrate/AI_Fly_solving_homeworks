def calculate_total(prices, discount_percent):
    """Return the order total.

    ``discount_percent`` is a percentage of the subtotal (e.g. 10 means 10% off),
    not an absolute amount.
    """
    subtotal = sum(prices)
    return subtotal - subtotal * discount_percent / 100