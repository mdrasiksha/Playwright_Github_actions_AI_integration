from playwright.sync_api import Page,expect
def test_browser_actions(page:Page):
     # Open application
    page.goto("https://www.saucedemo.com/")
     # Fill username and password
    page.locator("#user-name").fill("statndar_user")
    page.locator("#password").fill("secreat_sauce")

    #click_login
    page.get_by_role("button",name="login").click()
    #verify successful login
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
    # Select dropdown option: Price low to high
    page.locator("[data-test='product-sort-container']"
    ).select_option("lohi")
    # Verify dropdown selection
    expect(
        page.locator("[data-test='product-sort-container']")
    ).to_have_value("lohi")
    # Add first product to cart
    page.locator(
        "[data-test='add-to-cart-sauce-labs-onesie']"
    ).click()
    # Verify Remove button appears
    expect(
        page.locator("[data-test='remove-sauce-labs-onesie']")
    ).to_be_visible()

    # Verify cart badge
    expect(
        page.locator("[data-test='shopping-cart-badge']")
    ).to_have_text("1")
