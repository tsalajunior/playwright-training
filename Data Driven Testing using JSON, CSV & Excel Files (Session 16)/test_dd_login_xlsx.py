import pytest
from playwright.sync_api import expect, Page
from pathlib import Path
import openpyxl

path = Path(__file__).parent / "testdata"

# read xlsx file
login_data = []
workbook = openpyxl.load_workbook(path / "data.xlsx")
sheet = workbook["Sheet1"]  # or workbook.active

for row in sheet.iter_rows(min_row=2, values_only=True): # min_row=2 means: skip the first row, values_only=True for data not objects
    email, password, validity = row
    login_data.append((str(email or ""), str(password or ""), str(validity or "")))
workbook.close()


@pytest.mark.parametrize("email,password,validity",login_data)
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
