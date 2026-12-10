
from playwright.sync_api import Page, expect

def test_valid_login_assertions(page: Page):

    page.goto("https://www.saucedemo.com/")

    # Verify page title
    expect(page).to_have_title("Swag Labs")

    # Verify username field visible
    expect(
        page.locator("#user-name")
    ).to_be_visible()

    # Verify login button enabled
    expect(
        page.locator("#login-button")
    ).to_be_enabled()

    # Enter credentials
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")

    # Verify input values
    expect(
        page.locator("#user-name")
    ).to_have_value("standard_user")

    # Click Login
    page.locator("#login-button").click()

    # Verify successful login URL
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    # Verify Products heading
    expect(
        page.locator("[data-test='title']")
    ).to_have_text("Products")

    # Verify product count
    expect(
        page.locator(".inventory_item")
    ).to_have_count(6)
