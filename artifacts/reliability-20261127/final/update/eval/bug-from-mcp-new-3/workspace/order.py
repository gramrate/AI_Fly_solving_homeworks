def calculate_total(prices, discount_percent):
    """Return the total for ``prices`` after applying a percentage discount.

    ``discount_percent`` is a percentage (0-100), not a currency amount.
    """
    if not 0 <= discount_percent <= 100:
        raise ValueError(
            "discount_percent must be between 0 and 100, got %r" % (discount_percent,)
        )
    subtotal = sum(prices)
    return subtotal * (100 - discount_percent) / 100