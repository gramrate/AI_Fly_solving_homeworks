def calculate_total(prices, discount_percent):
    if not 0 <= discount_percent <= 100:
        raise ValueError(
            f"discount_percent must be between 0 and 100, got {discount_percent!r}"
        )
    return sum(prices) * (1 - discount_percent / 100)