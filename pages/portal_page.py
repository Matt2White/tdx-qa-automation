"""
portal_page.py — Page Object for the TDX Self-Service Portal.

Target: https://demotemplate.teamdynamix.com/TDClient/
"""
from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class PortalPage(BasePage):
    # ── Selectors ──────────────────────────────────────────────────────────────
    # Update these if the demo site changes markup.
    SEARCH_INPUT    = "input[type='search'], input[placeholder*='search' i]"
    SERVICE_CATALOG = "a[href*='Requests']"
    KB_LINK         = "a[href*='KB'], a[href*='Knowledge']"
    TICKET_FORM     = "form[id*='ticket'], form[id*='request']"
    SUBMIT_BUTTON   = "button[type='submit'], input[type='submit']"

    PORTAL_PATH = "/TDClient/2158/Portal/Home/"

    def __init__(self, page: Page):
        super().__init__(page)

    # ── Actions ────────────────────────────────────────────────────────────────

    def go_to_portal(self):
        """Navigate to the self-service portal home."""
        self.navigate(self.PORTAL_PATH)

    def search(self, query: str):
        """Enter a search term and submit."""
        self.page.locator(self.SEARCH_INPUT).first.fill(query)
        self.page.keyboard.press("Enter")
        self.wait_for_load()

    def click_service_catalog(self):
        """Navigate to the Service Catalog / Requests section."""
        self.page.locator(self.SERVICE_CATALOG).first.click()
        self.wait_for_load()

    def click_knowledge_base(self):
        """Navigate to the Knowledge Base section."""
        self.page.locator(self.KB_LINK).first.click()
        self.wait_for_load()

    # ── Assertions ─────────────────────────────────────────────────────────────

    def assert_portal_loaded(self):
        """Confirm the portal home page is loaded."""
        expect(self.page).not_to_have_url("about:blank")
        # The TDX portal should have 'Portal' or 'TeamDynamix' in title
        assert (
            "portal" in self.page.title().lower()
            or "teamdynamix" in self.page.title().lower()
        ), f"Unexpected page title: {self.page.title()}"

    def assert_search_results_visible(self):
        """Confirm search returned results."""
        results = self.page.locator("[class*='result'], [class*='search']")
        expect(results.first).to_be_visible(timeout=10_000)
