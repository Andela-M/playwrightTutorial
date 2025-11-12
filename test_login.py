import time

from playwright.sync_api import Playwright, sync_playwright, expect
from pom.login_page import LoginPage


def test_login_and_verify(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.saucedemo.com/")
    login_page = LoginPage(page)
    login_page.submit_login("standard_user", "secret_sauce")
    expect(page.locator("[data-test=\"title\"]")).to_be_visible()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    test_login_and_verify(playwright)
    time.sleep(5)


