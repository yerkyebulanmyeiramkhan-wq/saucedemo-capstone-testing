
from decimal import Decimal


def calculate_subtotal(prices):
    """Calculate the subtotal of products in a shopping cart."""
    total = Decimal("0.00")

    for price in prices:
        amount = Decimal(str(price))

        if amount < 0:
            raise ValueError("Product price cannot be negative")

        total += amount

    return total.quantize(Decimal("0.01"))
