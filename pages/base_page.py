"""Base Page Object Model (POM) class for Playwright UI tests."""

from playwright.sync_api import Locator, Page, expect


class BasePage:
    """Shared base class providing common browser actions and assertions."""

    def __init__(self, page: Page) -> None:
        self.page = page

    def navigate(self, url: str) -> None:
        """Navigate to the given URL and wait for DOM content to load."""
        self.page.goto(url, wait_until="domcontentloaded")

    def locator(self, selector: str) -> Locator:
        """Return a Playwright Locator for the given selector."""
        return self.page.locator(selector)

    def get_title(self) -> str:
        """Return the current page title."""
        return self.page.title()

    def expect_visible(self, selector: str) -> None:
        """Assert that the element matching selector is visible."""
        expect(self.locator(selector)).to_be_visible()
