import re

import pytest
from playwright.sync_api import Page, expect

from pages.base_page import BasePage


@pytest.mark.ui
@pytest.mark.smoke
def test_login_page_loads_and_renders_form(page: Page, ui_base_url: str) -> None:
    """Verify the login page loads and renders the expected login form controls."""
    base_page = BasePage(page)
    login_url = f"{ui_base_url}/login"

    base_page.navigate(login_url)

    expect(page).to_have_url(re.compile(r"/login$"))
    expect(page).to_have_title("The Internet")
    expect(base_page.locator("h2")).to_have_text("Login Page")

    login_form = base_page.locator("form#login")
    username_input = base_page.locator("#username")
    password_input = base_page.locator("#password")
    submit_button = base_page.locator("button[type='submit']")

    expect(login_form).to_be_visible()
    expect(username_input).to_be_visible()
    expect(username_input).to_be_editable()
    expect(password_input).to_be_visible()
    expect(password_input).to_be_editable()
    expect(submit_button).to_be_visible()
    expect(submit_button).to_be_enabled()
