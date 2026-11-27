"""Order total calculation."""


def calculate_total(prices, discount_percent):
    """Return the order total after applying a percentage discount.

    ``discount_percent`` is a percentage of the subtotal, e.g. 10 means
    a 10% reduction: prices [100, 100] with 10 -> 180.
    """
    subtotal = sum(prices)
    return subtotal * (1 - discount_percent / 100)