
from playwright.sync_api import Page, expect
from utils.login_helper import login

def test_login_with_helper(page: Page):

    login(page, "standard_user", "secret_sauce")

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
