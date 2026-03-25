"""
test_portal_navigation.py

Smoke tests for the TDX self-service portal.
Run: pytest tests/test_portal_navigation.py -m smoke

Target site: https://demotemplate.teamdynamix.com
"""
import pytest
from pages.portal_page import PortalPage


@pytest.mark.smoke
@pytest.mark.ui
class TestPortalNavigation:

    def test_portal_home_loads(self, page):
        """Verify the portal home page loads without errors."""
        portal = PortalPage(page)
        portal.go_to_portal()
        portal.assert_portal_loaded()

    def test_page_title_is_present(self, page):
        """Verify page has a non-empty title."""
        portal = PortalPage(page)
        portal.go_to_portal()
        title = page.title()
        assert title, "Page title should not be empty"
        assert len(title) > 0

    def test_portal_url_is_reachable(self, page):
        """Verify no redirect to error page."""
        portal = PortalPage(page)
        portal.go_to_portal()
        assert "error" not in page.url.lower(), f"Portal redirected to error: {page.url}"
        assert "404" not in page.title().lower()

    @pytest.mark.regression
    def test_search_field_exists(self, page):
        """Verify a search input is present on the portal."""
        portal = PortalPage(page)
        portal.go_to_portal()
        search = page.locator(PortalPage.SEARCH_INPUT)
        assert search.count() > 0, "No search input found on portal home"

    @pytest.mark.regression
    def test_service_catalog_link_exists(self, page):
        """Verify at least one link to the Service Catalog / Requests exists."""
        portal = PortalPage(page)
        portal.go_to_portal()
        catalog_links = page.locator(PortalPage.SERVICE_CATALOG)
        assert catalog_links.count() > 0, "Service Catalog link not found"
