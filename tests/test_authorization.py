import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage


@pytest.mark.parametrize("user, password",
                         [
                             ("user.name@gmail.com","password"),
                             ("user.name@gmail.com", "  "),
                             ("  ", "password")
                         ]
)
@pytest.mark.regression
@pytest.mark.authorization
def test_wrong_email_or_password_authorization(login_page: LoginPage, user: str, password: str):
    login_page.visit("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login")
    login_page.fill_login_form(user, password)
    login_page.click_login_button()
    login_page.check_visible_wrong_email_or_password_alert()
