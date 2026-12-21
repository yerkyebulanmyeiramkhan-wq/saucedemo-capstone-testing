
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_valid_login(page: Page):
    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.navigate()
    login.login("standard_user", "secret_sauce")

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
    expect(inventory.title).to_have_text("Products")


def test_invalid_login(page: Page):
    login = LoginPage(page)

    login.navigate()
    login.login("standard_user", "wrong_password")

    expect(login.error_message).to_be_visible()
    expect(login.error_message).to_contain_text(
        "Username and password do not match"
    )


def test_locked_out_user(page: Page):
    login = LoginPage(page)

    login.navigate()
    login.login("locked_out_user", "secret_sauce")

    expect(login.error_message).to_be_visible()
    expect(login.error_message).to_contain_text(
        "Sorry, this user has been locked out"
    )
