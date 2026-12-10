
from playwright.sync_api import Page, expect

def test_login_using_locators(page: Page):

    page.goto("https://www.saucedemo.com/")

    # ID locator
    page.locator("#user-name").fill("standard_user")

    # CSS locator
    page.locator(
        "input[name='password']"
    ).fill("secret_sauce")

    # Role locator
    page.get_by_role(
        "button", name="Login"
    ).click()

    # URL assertion
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    # Text locator
    expect(
        page.get_by_text("Products", exact=True)
    ).to_be_visible()
