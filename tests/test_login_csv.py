
import csv
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage


CSV_PATH = (
    Path(__file__).resolve().parent.parent
    / "test_data"
    / "login_data.csv"
)


def load_login_data():

    with CSV_PATH.open(
        mode="r",
        encoding="utf-8",
        newline=""
    ) as file:

        reader = csv.DictReader(file)
        return list(reader)


test_data = load_login_data()


@pytest.fixture
def login_page(page):
    return LoginPage(page)


@pytest.mark.parametrize(
    "data",
    test_data,
    ids=[row["test_id"] for row in test_data]
)
def test_login_csv(login_page: LoginPage, data):

    username = data["username"]
    password = data["password"]
    expected_result = data["expected_result"]

    login_page.open()
    login_page.login(username, password)

    if expected_result == "success":

        expect(login_page.page).to_have_url(
            "https://www.saucedemo.com/inventory.html"
        )

    elif expected_result == "locked":

        expect(login_page.error_message).to_contain_text(
            "locked out"
        )

    elif expected_result == "invalid":

        expect(login_page.error_message).to_contain_text(
            "Username and password do not match"
        )

    else:
        pytest.fail(
            f"Unknown expected result: {expected_result}"
        )
