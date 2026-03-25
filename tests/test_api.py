"""
test_api.py

REST API tests against the TDX demo Web API.
Endpoint docs: https://demotemplate.teamdynamix.com/TDWebApi/

Run: pytest tests/test_api.py -m api

NOTE: Auth tests require TDX_USERNAME and TDX_PASSWORD in .env
      Read-only endpoint tests work without credentials.
"""
import pytest
import requests


@pytest.mark.api
class TestTdxApi:

    def test_api_root_is_reachable(self, api_base_url):
        """The TDWebApi root should return 200 or 401 (not 404/500)."""
        resp = requests.get(api_base_url, timeout=10, verify=False)
        assert resp.status_code in (200, 401, 403), (
            f"API root returned unexpected status: {resp.status_code}"
        )

    def test_auth_endpoint_exists(self, api_base_url):
        """POST /auth should return 400 (missing body) not 404."""
        resp = requests.post(f"{api_base_url}/auth", json={}, timeout=10, verify=False)
        assert resp.status_code != 404, "Auth endpoint missing — URL may have changed"

    def test_auth_with_bad_credentials_returns_401(self, api_base_url):
        """Bad credentials should return 401 Unauthorized."""
        resp = requests.post(
            f"{api_base_url}/auth",
            json={"username": "bad@user.com", "password": "wrongpassword"},
            timeout=10,
            verify=False,
        )
        assert resp.status_code in (400, 401), (
            f"Expected 401 for bad creds, got {resp.status_code}"
        )

    def test_auth_token_is_string(self, tdx_auth_token):
        """If credentials are configured, token should be a non-empty string."""
        if tdx_auth_token is None:
            pytest.skip("TDX_USERNAME/TDX_PASSWORD not set in .env — skipping auth test")
        assert isinstance(tdx_auth_token, str)
        assert len(tdx_auth_token) > 10, "Token looks too short to be valid"

    def test_ticket_types_endpoint(self, api_base_url, api_headers):
        """
        GET /tickets/types — should return JSON list (200) or 401 if auth required.
        This checks the endpoint shape, not the data.
        """
        resp = requests.get(
            f"{api_base_url}/tickets/types",
            headers=api_headers,
            timeout=10,
            verify=False,
        )
        assert resp.status_code in (200, 401, 403), (
            f"Unexpected status from /tickets/types: {resp.status_code}"
        )
        if resp.status_code == 200:
            data = resp.json()
            assert isinstance(data, list), "Expected a list of ticket types"

    def test_response_content_type_is_json(self, api_base_url, api_headers):
        """API responses should declare application/json content type."""
        resp = requests.get(
            f"{api_base_url}/tickets/types",
            headers=api_headers,
            timeout=10,
            verify=False,
        )
        if resp.status_code == 200:
            ct = resp.headers.get("Content-Type", "")
            assert "json" in ct.lower(), f"Expected JSON content type, got: {ct}"
