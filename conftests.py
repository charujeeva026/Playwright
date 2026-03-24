import pytest
from playwright.sync_api import sync_playwright


# This fixture will run a specific test function.
@pytest.fixture(scope="function")
def signup_page(page):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://lifegivers18.netlify.app/pages/signin")
        yield page
        browser.close()


# This fixture will run all the test  files in the module.
@pytest.fixture(scope="module")
def signup_page_module():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://lifegivers18.netlify.app/pages/signin")
        yield page
        browser.close()

# This fixture will run once for the entire test session.
@pytest.fixture(scope="session")
def signup_page_session():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://lifegivers18.netlify.app/pages/signin")
        yield page
        browser.close()


