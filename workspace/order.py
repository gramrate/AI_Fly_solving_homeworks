def calculate_total(prices: list[float], discount_percent: float) -> float:
    if not 0 <= discount_percent <= 100:
        raise ValueError(f"discount_percent must be in [0, 100], got {discount_percent}")
    return sum(prices) * (1 - discount_percent / 100)