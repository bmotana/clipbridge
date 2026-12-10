import pytest

from clipbridge.app import app as clipbridge_app


@pytest.fixture
def app(monkeypatch):
    """Configure the Flask app for an isolated test request."""
    monkeypatch.setitem(clipbridge_app.config, "TESTING", True)
    monkeypatch.setitem(clipbridge_app.config, "AUTH_TOKEN", None)
    return clipbridge_app
