def calculate_total(prices, discount_percent):
    """Total for the given prices with a percentage discount applied.

    ``discount_percent`` is a percentage (10 means 10% off), not a flat
    amount. The discount applies to the whole subtotal.
    """
    subtotal = sum(prices)
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    total = subtotal * (100 - discount_percent) / 100
    return round(total, 2)