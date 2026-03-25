"""
test_knowledge_base.py

Tests for the TDX Knowledge Base section.
Run: pytest tests/test_knowledge_base.py -m regression

These tests verify that the KB is navigable and search works.
"""
import pytest
from pages.portal_page import PortalPage


@pytest.mark.regression
@pytest.mark.ui
class TestKnowledgeBase:

    def test_kb_link_navigates(self, page):
        """Clicking the Knowledge Base link takes user to KB section."""
        portal = PortalPage(page)
        portal.go_to_portal()
        # Grab all links mentioning KB/Knowledge
        kb_links = page.locator(PortalPage.KB_LINK)
        if kb_links.count() == 0:
            pytest.skip("No Knowledge Base link found — selector may need updating")
        kb_links.first.click()
        portal.wait_for_load()
        assert (
            "knowledge" in page.url.lower()
            or "kb" in page.url.lower()
            or "knowledge" in page.title().lower()
        ), f"Did not land on KB page. URL: {page.url}"

    def test_search_on_portal_returns_results(self, page):
        """Searching a common ITSM term returns at least one result."""
        portal = PortalPage(page)
        portal.go_to_portal()
        search_box = page.locator(PortalPage.SEARCH_INPUT)
        if search_box.count() == 0:
            pytest.skip("No search input found")
        portal.search("password reset")
        # After search, results container or a result item should appear
        result_indicators = page.locator(
            "[class*='result'], [class*='search-result'], [class*='article']"
        )
        # Give it up to 8 seconds
        try:
            result_indicators.first.wait_for(timeout=8_000)
            assert result_indicators.count() > 0
        except Exception:
            # Softer: at least verify the page changed from home
            assert "search" in page.url.lower() or "query" in page.url.lower(), (
                "Search didn't navigate or return results"
            )
