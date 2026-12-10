
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_add_product_and_open_cart(page: Page):

    # Step 1: Login
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Step 2: Inventory page
    inventory_page = InventoryPage(page)

    expect(inventory_page.title).to_have_text("Products")

    # Step 3: Add two products
    inventory_page.add_product_to_cart(
        "sauce-labs-backpack"
    )
    inventory_page.add_product_to_cart(
        "sauce-labs-bike-light"
    )

    expect(inventory_page.cart_badge).to_have_text("2")

    # Step 4: Open cart
    inventory_page.open_cart()

    # Step 5: Verify cart
    cart_page = CartPage(page)

    expect(cart_page.title).to_have_text("Your Cart")
    expect(cart_page.cart_items).to_have_count(2)
