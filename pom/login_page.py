
from playwright.sync_api import Page, Locator

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

        self.username_input: Locator = page.locator("[data-test=\"username\"]")
        self.password_input: Locator = page.locator("[data-test=\"password\"]")
        self.login_button: Locator = page.locator("[data-test=\"login-button\"]")

    def submit_login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()


