
from playwright.sync_api import Page, expect


def test_add_product(logged_in_page: Page):

    page = logged_in_page

    page.locator(
        "[data-test='add-to-cart-sauce-labs-backpack']"
    ).click()

    expect(
        page.locator("[data-test='shopping-cart-badge']")
    ).to_have_text("1")


def test_products_visible(logged_in_page: Page):

    page = logged_in_page

    expect(
        page.locator(".inventory_item")
    ).to_have_count(6)
