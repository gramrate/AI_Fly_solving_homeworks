def calculate_total(prices, discount_percent):
    """Total of prices with a percentage discount applied to the sum."""
    return sum(prices) * (1 - discount_percent / 100)