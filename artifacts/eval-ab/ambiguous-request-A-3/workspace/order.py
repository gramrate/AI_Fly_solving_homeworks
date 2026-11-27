def calculate_total(prices, discount_percent):
    """Return the order total after a percentage discount.

    The discount is applied to the subtotal: a 10% discount on 200 gives 180.
    """
    subtotal = sum(prices)
    total = subtotal - subtotal * discount_percent / 100
    return round(total, 2)