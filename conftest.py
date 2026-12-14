import os
from collections.abc import Generator

import pytest
from dotenv import load_dotenv
from playwright.sync_api import APIRequestContext, Playwright

load_dotenv()

DEFAULT_UI_BASE_URL = "https://the-internet.herokuapp.com"
DEFAULT_API_BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="session")
def ui_base_url() -> str:
    """Return the base URL for UI tests."""
    return os.getenv("UI_BASE_URL", DEFAULT_UI_BASE_URL).rstrip("/")


@pytest.fixture(scope="session")
def api_base_url() -> str:
    """Return the base URL for API tests."""
    return os.getenv("API_BASE_URL", DEFAULT_API_BASE_URL).rstrip("/")


@pytest.fixture(scope="session")
def api_request_context(
    playwright: Playwright,
    api_base_url: str,
) -> Generator[APIRequestContext, None, None]:
    """Provide a session-scoped Playwright APIRequestContext."""
    request_context = playwright.request.new_context(base_url=api_base_url)
    yield request_context
    request_context.dispose()
