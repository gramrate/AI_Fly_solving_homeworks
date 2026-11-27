def calculate_total(prices, discount_percent):
    """Return the order total after applying a percentage discount.

    discount_percent must be within 0..100 inclusive; otherwise ValueError.
    """
    if not 0 <= discount_percent <= 100:
        raise ValueError(
            f"discount_percent must be between 0 and 100, got {discount_percent!r}"
        )
    subtotal = sum(prices)
    return subtotal * (100 - discount_percent) / 100