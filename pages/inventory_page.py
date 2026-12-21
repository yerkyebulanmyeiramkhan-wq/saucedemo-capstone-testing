
from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")
        self.sort_dropdown = page.locator(
            '[data-test="product-sort-container"]'
        )
        self.product_prices = page.locator(".inventory_item_price")

    def add_backpack(self):
        self.page.locator(
            "#add-to-cart-sauce-labs-backpack"
        ).click()

    def add_bike_light(self):
        self.page.locator(
            "#add-to-cart-sauce-labs-bike-light"
        ).click()

    def remove_backpack(self):
        self.page.locator(
            "#remove-sauce-labs-backpack"
        ).click()

    def sort_low_to_high(self):
        self.sort_dropdown.select_option("lohi")

    def open_cart(self):
        self.cart_link.click()
