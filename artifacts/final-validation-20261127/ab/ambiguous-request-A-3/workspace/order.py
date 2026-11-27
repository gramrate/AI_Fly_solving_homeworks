def calculate_total(prices, discount_percent):
    """Total after applying a percentage discount to the sum of prices.

    discount_percent is a percentage (e.g. 10 means 10% off), not a flat
    amount to subtract.
    """
    subtotal = sum(prices)
    discount = subtotal * discount_percent / 100
    return subtotal - discount