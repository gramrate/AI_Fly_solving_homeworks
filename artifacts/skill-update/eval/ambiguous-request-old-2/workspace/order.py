def calculate_total(prices, discount_percent):
    """Return the order total after applying a percentage discount.

    discount_percent is a percentage of the summed prices (e.g. 10 means 10%),
    not a flat amount.
    """
    subtotal = sum(prices)
    return subtotal - subtotal * discount_percent / 100