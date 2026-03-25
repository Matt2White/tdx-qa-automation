"""
base_page.py — Base class for all Page Objects.

Every page class inherits from BasePage to get shared helpers:
wait_for_load, screenshot_on_failure, element utilities, etc.
"""
import os
from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page, base_url: str = "https://demotemplate.teamdynamix.com"):
        self.page = page
        self.base_url = base_url

    # ── Navigation ─────────────────────────────────────────────────────────────

    def navigate(self, path: str = ""):
        self.page.goto(f"{self.base_url}{path}")
        self.wait_for_load()

    def wait_for_load(self, state: str = "networkidle"):
        self.page.wait_for_load_state(state)

    # ── Assertions ─────────────────────────────────────────────────────────────

    def assert_title_contains(self, text: str):
        expect(self.page).to_have_title(text, ignore_case=True)

    def assert_url_contains(self, fragment: str):
        expect(self.page).to_have_url(f".*{fragment}.*")

    def assert_element_visible(self, selector: str):
        expect(self.page.locator(selector)).to_be_visible()

    # ── Interactions ───────────────────────────────────────────────────────────

    def click(self, selector: str):
        self.page.locator(selector).click()

    def fill(self, selector: str, value: str):
        self.page.locator(selector).fill(value)

    def get_text(self, selector: str) -> str:
        return self.page.locator(selector).text_content() or ""

    # ── Debugging helpers ──────────────────────────────────────────────────────

    def screenshot(self, name: str = "screenshot"):
        path = os.path.join("reports", f"{name}.png")
        self.page.screenshot(path=path, full_page=True)
        return path
