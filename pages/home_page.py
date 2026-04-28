"""
Amazon Home Page – Page Object Model.
Handles navigation, popups, and search functionality.
"""


class AmazonHomePage:
    """Page object for Amazon's home/search page."""

    URL = "https://www.amazon.com"

    # ── Locators ──
    SEARCH_BOX = "#twotabsearchtextbox"
    SEARCH_BUTTON = "#nav-search-submit-button"
    DISMISS_POPUP = "input[data-action-type='DISMISS']"
    LOCATION_POPUP_DISMISS = "#GLUXConfirmClose, .a-popover-footer input"

    def __init__(self, page):
        self.page = page

    def navigate(self):
        """Navigate to Amazon.com and wait for the page to load."""
        self.page.goto(self.URL, wait_until="domcontentloaded", timeout=30000)
        # Wait for the search box to appear
        self.page.locator(self.SEARCH_BOX).wait_for(state="visible", timeout=15000)
        # Dismiss any delivery location popups
        self._dismiss_popups()

    def _dismiss_popups(self):
        """Dismiss common Amazon popups (delivery location, etc.)."""
        self.page.wait_for_timeout(2000)
        for selector in [self.DISMISS_POPUP, self.LOCATION_POPUP_DISMISS]:
            try:
                popup = self.page.locator(selector).first
                if popup.is_visible():
                    popup.click()
                    self.page.wait_for_timeout(1000)
            except Exception:
                pass

    def set_us_location(self, zip_code="10001"):
        """Set delivery location to a US zip code to ensure prices and Buy Box appear."""
        try:
            print("   [INFO] Setting US delivery location...")
            self.page.locator("#nav-global-location-popover-link").click(timeout=5000)
            self.page.wait_for_timeout(2000)
            zip_input = self.page.locator("#GLUXZipUpdateInput")
            if zip_input.is_visible():
                zip_input.fill(zip_code)
                self.page.locator("#GLUXZipUpdate, #GLUXZipUpdate-announce").first.click(timeout=3000)
                self.page.wait_for_timeout(2000)
                # Click Continue/Done to refresh page
                self.page.locator(".a-popover-footer input[type='submit'], .a-popover-footer .a-button-input, #GLUXConfirmClose").first.click(timeout=3000)
                self.page.wait_for_load_state("domcontentloaded", timeout=10000)
                print("   [INFO] Location set successfully.")
        except Exception as e:
            print(f"   [WARN] Could not set US location: {e}")

    def search_product(self, product_name: str):
        """Type a product name in the search box and submit."""
        search_box = self.page.locator(self.SEARCH_BOX)
        search_box.wait_for(state="visible", timeout=10000)
        
        # Press Escape to clear any lingering popovers
        self.page.keyboard.press("Escape")
        self.page.wait_for_timeout(500)
        
        # Use force=True to bypass backdrop if it's still there
        search_box.click(force=True)
        search_box.fill(product_name)
        self.page.locator(self.SEARCH_BUTTON).click(force=True)
        self.page.wait_for_load_state("domcontentloaded", timeout=15000)
