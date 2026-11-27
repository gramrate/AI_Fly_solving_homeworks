def calculate_total(prices, discount_percent):
    """Sum prices and apply discount_percent as a percentage of that sum."""
    return sum(prices) * (1 - discount_percent / 100)