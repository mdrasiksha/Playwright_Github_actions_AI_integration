
from playwright.sync_api import Page

def login(page: Page, username: str, password: str):
    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill(username)
    page.locator("#password").fill(password)
    page.locator("#login-button").click()
