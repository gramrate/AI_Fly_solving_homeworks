def calculate_total(prices, discount_percent):
    """Return the order total after a percentage discount.

    discount_percent is a percentage (0-100) applied to the sum of prices.
    """
    subtotal = sum(prices)
    discount = subtotal * discount_percent / 100
    return subtotal - discount