def calculate_total(prices, discount_percent):
    """Total of prices after applying a percentage discount.

    discount_percent is a percentage in the inclusive range 0..100
    (0 = no discount, 100 = free). Values outside that range are rejected.
    """
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError(
            f"discount_percent must be between 0 and 100, got {discount_percent!r}"
        )
    subtotal = sum(prices)
    return subtotal * (100 - discount_percent) / 100