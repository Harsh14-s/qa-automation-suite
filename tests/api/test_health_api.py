import pytest
from playwright.sync_api import APIRequestContext


@pytest.mark.api
@pytest.mark.smoke
def test_health_api_get_post(api_request_context: APIRequestContext) -> None:
    """Verify GET /posts/1 returns HTTP 200 and expected JSON keys."""
    response = api_request_context.get("/posts/1")

    assert response.status == 200
    assert response.ok

    payload = response.json()
    expected_keys = {"userId", "id", "title", "body"}
    assert expected_keys.issubset(payload.keys())
    assert payload["id"] == 1
    assert isinstance(payload["userId"], int)
    assert isinstance(payload["title"], str) and payload["title"]
    assert isinstance(payload["body"], str) and payload["body"]
