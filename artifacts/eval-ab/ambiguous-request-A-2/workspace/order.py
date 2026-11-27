def calculate_total(prices, discount_percent):
    """Total for a list of prices, with `discount_percent` taken off the subtotal.

    The discount is a percentage of the sum of `prices`, not an absolute amount:
    calculate_total([100, 100], 10) == 180.
    """
    subtotal = sum(prices)
    return subtotal - subtotal * discount_percent / 100