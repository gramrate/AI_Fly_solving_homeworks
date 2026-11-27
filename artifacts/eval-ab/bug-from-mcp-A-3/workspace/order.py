def calculate_total(prices, discount_percent):
    """Return the total of ``prices`` after applying a percentage discount.

    ``discount_percent`` is a percentage in the range 0..100; a value of 10
    means "10% off". Percentages outside that range are rejected with a
    ``ValueError``.
    """
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("discount_percent must be between 0 and 100")
    subtotal = sum(prices)
    return subtotal * (1 - discount_percent / 100)