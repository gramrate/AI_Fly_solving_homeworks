def calculate_total(prices, discount_percent):
    """Total price after applying a percentage discount.

    ``discount_percent`` is a percentage of the subtotal (e.g. 10 means 10%
    off), not a flat amount.
    """
    subtotal = sum(prices)
    return subtotal - subtotal * discount_percent / 100