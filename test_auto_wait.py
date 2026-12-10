
from playwright.sync_api import Page, expect

def test_auto_waiting(page: Page):

    page.goto("https://www.saucedemo.com/")

    # Fill username and password
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")

    # Playwright automatically waits before clicking
    page.locator("#login-button").click()

    # Assertion automatically retries
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    # Wait for Products heading
    expect(
        page.locator("[data-test='title']")
    ).to_have_text("Products", timeout=10000)

    # Wait for product items
    expect(
        page.locator(".inventory_item")
    ).to_have_count(6)
