
from decimal import Decimal

import pytest

from calculator import calculate_subtotal


@pytest.fixture
def sample_cart():
    return [29.99, 9.99]


def test_two_product_subtotal(sample_cart):
    assert calculate_subtotal(sample_cart) == Decimal("39.98")


@pytest.mark.parametrize(
    "prices, expected",
    [
        ([], "0.00"),
        ([15.99], "15.99"),
        ([10.00, 20.00, 5.50], "35.50"),
    ],
)
def test_subtotal_scenarios(prices, expected):
    assert calculate_subtotal(prices) == Decimal(expected)


def test_negative_price():
    with pytest.raises(ValueError):
        calculate_subtotal([10.00, -5.00])
