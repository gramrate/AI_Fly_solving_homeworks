def calculate_total(prices, discount_percent):
    """Sum the prices and apply the discount as a percentage of that sum."""
    subtotal = sum(prices)
    return subtotal - subtotal * discount_percent / 100