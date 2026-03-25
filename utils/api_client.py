"""
api_client.py — Thin wrapper around the TDX REST API.

Usage:
    from utils.api_client import TdxApiClient
    client = TdxApiClient()
    client.authenticate("user@example.com", "password")
    tickets = client.get_ticket_types()
"""
import os
import requests
from dotenv import load_dotenv

load_dotenv()

# Suppress SSL warnings for the demo cert
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class TdxApiClient:
    BASE_URL = os.getenv("TDX_API_BASE", "https://demotemplate.teamdynamix.com/TDWebApi/api")

    def __init__(self):
        self.token: str | None = None
        self.session = requests.Session()
        self.session.verify = False
        self.session.headers.update({"Content-Type": "application/json"})

    # ── Auth ───────────────────────────────────────────────────────────────────

    def authenticate(self, username: str | None = None, password: str | None = None) -> bool:
        """
        Get a JWT token from /auth and store it on self.token.
        Falls back to TDX_USERNAME / TDX_PASSWORD env vars.
        Returns True on success.
        """
        username = username or os.getenv("TDX_USERNAME")
        password = password or os.getenv("TDX_PASSWORD")
        if not username or not password:
            raise ValueError("Credentials required: pass args or set TDX_USERNAME/TDX_PASSWORD in .env")

        resp = self.session.post(
            f"{self.BASE_URL}/auth",
            json={"username": username, "password": password},
            timeout=10,
        )
        resp.raise_for_status()
        self.token = resp.text.strip().strip('"')
        self.session.headers.update({"Authorization": f"Bearer {self.token}"})
        return True

    # ── Tickets ────────────────────────────────────────────────────────────────

    def get_ticket_types(self, app_id: int = 0) -> list[dict]:
        """Return available ticket types."""
        resp = self.session.get(f"{self.BASE_URL}/tickets/types", timeout=10)
        resp.raise_for_status()
        return resp.json()

    def get_ticket(self, app_id: int, ticket_id: int) -> dict:
        """Fetch a single ticket by ID."""
        resp = self.session.get(f"{self.BASE_URL}/{app_id}/tickets/{ticket_id}", timeout=10)
        resp.raise_for_status()
        return resp.json()

    # ── People ─────────────────────────────────────────────────────────────────

    def search_people(self, search_text: str) -> list[dict]:
        """Search for users by name or email."""
        resp = self.session.post(
            f"{self.BASE_URL}/people/search",
            json={"SearchText": search_text, "MaxResults": 25},
            timeout=10,
        )
        resp.raise_for_status()
        return resp.json()

    # ── Assets ─────────────────────────────────────────────────────────────────

    def get_asset_statuses(self, app_id: int = 0) -> list[dict]:
        """Return available asset status values."""
        resp = self.session.get(f"{self.BASE_URL}/{app_id}/assets/statuses", timeout=10)
        resp.raise_for_status()
        return resp.json()

    # ── Utility ────────────────────────────────────────────────────────────────

    def get(self, endpoint: str, **kwargs) -> requests.Response:
        """Generic authenticated GET. endpoint is relative to BASE_URL."""
        return self.session.get(f"{self.BASE_URL}/{endpoint.lstrip('/')}", timeout=10, **kwargs)

    def post(self, endpoint: str, payload: dict, **kwargs) -> requests.Response:
        """Generic authenticated POST."""
        return self.session.post(f"{self.BASE_URL}/{endpoint.lstrip('/')}", json=payload, timeout=10, **kwargs)
