"""
Amazon Search Results Page – Page Object Model.
Handles selecting a product from search results.

NOTE: Amazon's DOM structure has the <a> tag as the PARENT of <h2>,
not the child. The correct hierarchy is: a > h2 > span (product title).
"""


class SearchResultsPage:
    """Page object for Amazon's search results listing."""

    # ── Locators ──
    RESULTS_CONTAINER = ".s-main-slot"
    PRODUCT_RESULTS = "div[data-component-type='s-search-result']"
    # Amazon wraps h2 inside <a>, so we target the parent <a> of h2
    PRODUCT_TITLE_LINK = "a.a-text-normal"
    PRODUCT_TITLE_H2 = "h2"

    def __init__(self, page):
        self.page = page

    def wait_for_results(self):
        """Wait for search results to fully load."""
        # Wait for the main results slot
        self.page.locator(self.RESULTS_CONTAINER).wait_for(
            state="visible", timeout=20000
        )
        # Wait for at least one search result card to appear
        self.page.locator(self.PRODUCT_RESULTS).first.wait_for(
            state="visible", timeout=20000
        )
        # Extra wait for dynamic content to stabilize
        self.page.wait_for_timeout(3000)

    def click_first_product(self):
        """
        Click the first product in search results.
        Returns the page where the product detail is loaded.
        """
        self.wait_for_results()

        # Find all product results
        results = self.page.locator(self.PRODUCT_RESULTS)
        count = results.count()
        print(f"   [INFO] Found {count} search result items")

        if count == 0:
            raise Exception("No products found in search results")

        # Iterate through results to find the first one with a clickable title
        for i in range(min(count, 10)):
            result = results.nth(i)
            # Amazon structure: <a class="a-text-normal"> <h2> <span>Title</span> </h2> </a>
            title_link = result.locator("h2").first

            try:
                if title_link.count() > 0 and title_link.is_visible():
                    title_text = title_link.inner_text().strip()
                    if not title_text:
                        continue
                    print(f"   [INFO] Clicking product: {title_text[:70]}...")

                    # Try clicking – product may open in a new tab or same tab
                    try:
                        initial_pages = len(self.page.context.pages)
                        title_link.click(timeout=5000)
                        
                        # Wait a bit to let new tab open if it's going to
                        self.page.wait_for_timeout(2000)
                        
                        if len(self.page.context.pages) > initial_pages:
                            new_page = self.page.context.pages[-1]
                            new_page.wait_for_load_state("domcontentloaded", timeout=15000)
                            return new_page
                        else:
                            self.page.wait_for_load_state("domcontentloaded", timeout=15000)
                            return self.page
                    except Exception as e:
                        print(f"   [WARN] Click failed for this product: {e}")
                        continue
            except Exception as e:
                print(f"   [WARN] Skipping result {i}: {e}")
                continue

        raise Exception("Could not click any product from search results")
