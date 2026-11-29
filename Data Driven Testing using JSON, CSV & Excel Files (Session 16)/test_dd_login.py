import pytest
from playwright.sync_api import expect, Playwright, Page

"""
all combinations:
* valid - s - passed
* valid - u - failed

* invalid - s - failed
* invalid - u - passed
"""

login_test_data = [
    ("justech.agency@gmail.com", "wxcvbnwx", "valid"),
    ("boska.agency@gmail.com", "12346474", "invalid"),
    ("eren@yahoo.com", "jsiaondt635", "invalid"),
    ("", "", "invalid"),
]


@pytest.mark.parametrize("email,password,validity", login_test_data)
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
        expect(error_message).to_be_visible(timeout=5000) # checking error message

        expect(page).to_have_url("https://demowebshop.tricentis.com/login") # checking login page
        
