
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_valid_login(page: Page):

    login_page = LoginPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(page)

    expect(inventory_page.title).to_have_text("Products")
    expect(inventory_page.products).to_have_count(6)


def test_invalid_login(page: Page):

    login_page = LoginPage(page)

    login_page.open()
    login_page.login("invalid_user", "wrong_password")

    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_contain_text(
        "Username and password do not match"
    )


def test_add_backpack_to_cart(page: Page):

    login_page = LoginPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(page)

    inventory_page.add_product_to_cart("sauce-labs-backpack")

    expect(inventory_page.cart_badge).to_have_text("1")
