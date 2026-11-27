def calculate_total(prices, discount_percent):
    """Return the total of `prices` after applying a percentage discount.

    `discount_percent` is a percentage in the inclusive range 0..100.
    """
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    subtotal = sum(prices)
    return subtotal * (100 - discount_percent) / 100