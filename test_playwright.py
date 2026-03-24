import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def signup_page(page):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://lifegivers18.netlify.app/pages/signin")
        yield page
        browser.close()

@pytest.fixture(scope="module")
def signup_page_module():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://lifegivers18.netlify.app/pages/signin")
        yield page
        browser.close()

@pytest.fixture(scope="session")
def signup_page_session():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://lifegivers18.netlify.app/pages/signin")
        yield page
        browser.close()



# Create a testing scenario where different setups are required at different levels of execution (per test, per file, entire run).Python (Tuples, Dictionaries, Strings) – Medium Level
def test_signup(signup_page):
    signup_page.wait_for_load_state("networkidle")

    signup_page.locator("#fullname").fill("saru")
    signup_page.locator("#phone").fill("1234567890")
    signup_page.locator("#password").fill("password123")
    signup_page.locator("#confirmPassword").fill("password123")

    signup_page.get_by_role("button", name="Sign Up").click()

    signup_page.wait_for_url("**/login")

    assert "login" in signup_page.url


# You are using Playwright to test a web application.
# Explain how:

# A browser is launched for testing
# A page is used to perform actions in tests
Answer:
A browser is launched for testing using playwright like calling a launch method on the browser (chromium, firefox, webkit)
For example: browser= playwright.chromium.launch(headless=False)
this (headless=False) is used to see the browser on running time on the screen.If it is True means it will not show to us and it will run in the background.

A page is used to create a new context and the new page u mean new_context means it will create a new browser for temporary use and new_page is to create a new page in the browser.