def calculate_total(prices, discount_percent):
    """Total for the given prices with a percentage discount applied to the subtotal."""
    subtotal = sum(prices)
    return subtotal - subtotal * discount_percent / 100