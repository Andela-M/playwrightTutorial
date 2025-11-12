import pytest
from playwright.sync_api import Page, expect
from pom.login_page import LoginPage


@pytest.fixture(scope="function")
def logged_in_page(page: Page) -> Page:
    page.goto("https://www.saucedemo.com/")
    login_page = LoginPage(page)
    login_page.submit_login("standard_user", "secret_sauce")
    expect(page.locator("[data-test=\"title\"]")).to_be_visible()

    yield page
