from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login")

    email_login_input = page.get_by_test_id("login-form-email-input").locator("input")
    password_login_input = page.get_by_test_id("login-form-password-input").locator("input")
    login_button = page.get_by_test_id("login-page-login-button")
    registration_link = page.get_by_test_id("login-page-registration-link")

    expect(email_login_input).to_be_visible()
    expect(password_login_input).to_be_visible()
    expect(login_button).to_be_visible()

    registration_link.click()

    email_registration_input = page.get_by_test_id("registration-form-email-input").locator("input")
    username_registration_input = page.get_by_test_id("registration-form-username-input").locator("input")
    password_input = page.get_by_test_id("registration-form-password-input").locator("input")
    registration_button = page.get_by_test_id("registration-page-registration-button")

    page.wait_for_timeout(5000)


