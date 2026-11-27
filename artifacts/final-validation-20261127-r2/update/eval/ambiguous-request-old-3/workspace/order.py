def calculate_total(prices, discount_percent):
    """Return the order total after applying a percentage discount.

    discount_percent is a percentage (e.g. 10 means 10% off) applied to the
    sum of the item prices.
    """
    subtotal = sum(prices)
    return subtotal - subtotal * discount_percent / 100