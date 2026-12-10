
from playwright.sync_api import Page


class CartPage:

    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator("[data-test='title']")
        self.cart_items = page.locator(".cart_item")
        self.checkout_button = page.locator(
            "[data-test='checkout']"
        )

    def get_cart_item_count(self) -> int:
        return self.cart_items.count()

    def click_checkout(self):
        self.checkout_button.click()
