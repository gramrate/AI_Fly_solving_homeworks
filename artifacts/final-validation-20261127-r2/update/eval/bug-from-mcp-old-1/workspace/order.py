def calculate_total(prices, discount_percent):
    """Return the total of ``prices`` with ``discount_percent`` applied.

    ``discount_percent`` is a percentage (0..100), not a currency amount.
    Values outside that range raise ``ValueError``.
    """
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    return sum(prices) * (100 - discount_percent) / 100