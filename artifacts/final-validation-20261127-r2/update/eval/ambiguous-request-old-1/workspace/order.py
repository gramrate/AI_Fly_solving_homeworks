def calculate_total(prices, discount_percent):
    """Return the order total after a percentage discount.

    discount_percent is a percentage of the subtotal (e.g. 10 means 10% off),
    not a flat amount subtracted from the subtotal.
    """
    subtotal = sum(prices)
    return subtotal * (100 - discount_percent) / 100