
from playwright.sync_api import Page


class InventoryPage:

    def __init__(self, page: Page):
        self.page = page

        self.title = page.locator("[data-test='title']")
        self.products = page.locator(".inventory_item")
        self.cart_badge = page.locator(
            "[data-test='shopping-cart-badge']"
        )
        self.cart_link = page.locator(
            "[data-test='shopping-cart-link']"
        )

    def add_product_to_cart(self, product_id: str):
        self.page.locator(
            f"[data-test='add-to-cart-{product_id}']"
        ).click()

    def remove_product_from_cart(self, product_id: str):
        self.page.locator(
            f"[data-test='remove-{product_id}']"
        ).click()

    def open_cart(self):
        self.cart_link.click()

    def get_product_count(self) -> int:
        return self.products.count()
