def calculate_total(prices, discount_percent):
    """Return the sum of prices with a percentage discount applied.

    discount_percent must be a number in the range 0..100 inclusive;
    anything outside that range raises ValueError.
    """
    if not 0 <= discount_percent <= 100:
        raise ValueError(
            "discount_percent must be between 0 and 100, got %r" % (discount_percent,)
        )
    total = sum(prices)
    return total - total * discount_percent / 100