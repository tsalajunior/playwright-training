import pytest
from playwright.sync_api import expect, Page
import csv
from pathlib import Path

path = Path(__file__).parent / "testdata"
login_data = []

# read csv file
file = open(path / "data.csv", newline="", encoding="utf-8")
reader = csv.DictReader(file)
for row in reader:
    login_data.append((row["email"], row["password"], row["validity"]))


@pytest.mark.parametrize("email,password,validity", login_data)
def test_login(email, password, validity, page: Page):
    page.goto("https://demowebshop.tricentis.com/login")

    # fill the login form
    page.locator("#Email").fill(email)
    page.locator("#Password").fill(password)
    btnLogin = page.locator(".button-1.login-button")
    btnLogin.click()

    # validation
    if validity == "valid":
        logout_link = page.locator(".ico-logout")
        expect(logout_link).to_be_visible(timeout=5000)
    else:
        error_message = page.locator(".validation-summary-errors")
        expect(error_message).to_be_visible(timeout=5000)  # checking error message

        expect(page).to_have_url(
            "https://demowebshop.tricentis.com/login"
        )  # checking login page
