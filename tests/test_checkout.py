
import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage


@pytest.fixture
def checkout(page: Page):
    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.navigate()
    login.login("standard_user", "secret_sauce")

    inventory.add_backpack()
    inventory.open_cart()

    checkout_page = CheckoutPage(page)
    checkout_page.start_checkout()

    return checkout_page


def test_checkout_missing_first_name(checkout):
    checkout.enter_information("", "Student", "22030")

    expect(checkout.error_message).to_be_visible()
    expect(checkout.error_message).to_contain_text(
        "First Name is required"
    )


def test_successful_checkout(checkout):
    checkout.enter_information("Test", "Student", "22030")
    checkout.finish_order()

    expect(checkout.complete_header).to_have_text(
        "Thank you for your order!"
    )
    expect(checkout.page).to_have_url(
        "https://www.saucedemo.com/checkout-complete.html"
    )
