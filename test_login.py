from playwright.sync_api import Page, expect

def test_valid_login(page:Page):
    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

def test_invalid_login(page:Page):
    page.locator("#username").fill("invalid_user")
    page.locator("#password").fill("wrong_password")
    page.locator("#login_button").click()
    expect(
        page.locator('[data-test="error"]')).to_be_visible()