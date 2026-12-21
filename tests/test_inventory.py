
import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.fixture
def inventory(page: Page):
    login = LoginPage(page)
    login.navigate()
    login.login("standard_user", "secret_sauce")
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
    return InventoryPage(page)


def test_add_two_products(inventory):
    inventory.add_backpack()
    inventory.add_bike_light()

    expect(inventory.cart_badge).to_have_text("2")


def test_remove_product(inventory):
    inventory.add_backpack()
    inventory.add_bike_light()
    inventory.remove_backpack()

    expect(inventory.cart_badge).to_have_text("1")


def test_sort_products_low_to_high(inventory):
    inventory.sort_low_to_high()

    prices = [
        float(price.replace("$", ""))
        for price in inventory.product_prices.all_text_contents()
    ]

    assert len(prices) > 0
    assert prices == sorted(prices)
