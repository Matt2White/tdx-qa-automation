"""
conftest.py — Shared fixtures for all tests.
Playwright browser, page, and API session setup lives here.
"""
import os
import pytest
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

load_dotenv()

BASE_URL = os.getenv("TDX_BASE_URL", "https://demotemplate.teamdynamix.com")
API_BASE  = os.getenv("TDX_API_BASE",  f"{BASE_URL}/TDWebApi/api")


# ── Browser / page ────────────────────────────────────────────────────────────

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Global browser options: widescreen viewport, ignore HTTPS errors."""
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 800},
        "ignore_https_errors": True,
    }


@pytest.fixture(scope="function")
def page(browser):
    """Fresh page per test. Navigates to BASE_URL to start."""
    p = browser.new_page()
    p.goto(BASE_URL)
    yield p
    p.close()


# ── API session ───────────────────────────────────────────────────────────────

@pytest.fixture(scope="session")
def api_base_url():
    return API_BASE


@pytest.fixture(scope="session")
def tdx_auth_token():
    """
    Fetches a JWT bearer token from the TDX demo API.
    Credentials pulled from .env (TDX_USERNAME / TDX_PASSWORD).
    Falls back to None so API tests can skip gracefully.
    """
    import requests
    username = os.getenv("TDX_USERNAME")
    password = os.getenv("TDX_PASSWORD")
    if not username or not password:
        return None
    resp = requests.post(
        f"{API_BASE}/auth",
        json={"username": username, "password": password},
        timeout=10,
    )
    if resp.status_code == 200:
        return resp.text.strip().strip('"')
    return None


@pytest.fixture(scope="session")
def api_headers(tdx_auth_token):
    headers = {"Content-Type": "application/json"}
    if tdx_auth_token:
        headers["Authorization"] = f"Bearer {tdx_auth_token}"
    return headers
