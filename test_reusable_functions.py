
from playwright.sync_api import Page, expect


# Reusable function
def login(page: Page, username: str, password: str):
    page.goto("https://www.saucedemo.com/")

    page.locator("#user-name").fill(username)
    page.locator("#password").fill(password)
    page.locator("#login-button").click()


# Test 1: Valid login
def test_valid_login(page: Page):

    login(page, "standard_user", "secret_sauce")

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )


# Test 2: Add product to cart
def test_add_product(page: Page):

    login(page, "standard_user", "secret_sauce")

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    page.locator(
        "[data-test='add-to-cart-sauce-labs-backpack']"
    ).click()

    expect(
        page.locator("[data-test='shopping-cart-badge']")
    ).to_have_text("1")
