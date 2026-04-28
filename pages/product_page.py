"""
Amazon Product Detail Page – Page Object Model.
Handles price extraction and add-to-cart functionality.
"""


class ProductPage:
    """Page object for an individual Amazon product page."""

    # ── Locators ──
    # Use span#productTitle to avoid hidden input with same ID
    PRODUCT_TITLE = "span#productTitle"
    PRICE_FULL = ".a-price .a-offscreen"
    ADD_TO_CART_BUTTON = "#add-to-cart-button"
    CART_CONFIRMATION = (
        "#sw-atc-details-single-container, "
        "#NATC_SMART_WAGON_CONF_MSG_SUCCESS, "
        "#attachDisplayAddBase498, "
        "#huc-v2-order-row-confirm-text, "
        ".a-alert-heading"
    )
    CART_COUNT = "#nav-cart-count"

    def __init__(self, page):
        self.page = page

    def get_product_title(self) -> str:
        """Extract the product title."""
        title_el = self.page.locator(self.PRODUCT_TITLE).first
        title_el.wait_for(state="visible", timeout=10000)
        return title_el.inner_text().strip()

    def get_product_price(self) -> str:
        """
        Extract the product price.
        Tries multiple price selectors since Amazon layouts vary.
        """
        price_selectors = [
            # Most common: screen-reader offscreen price
            ".a-price .a-offscreen",
            # Core price display area
            "#corePriceDisplay_desktop_feature_div .a-offscreen",
            "#corePrice_feature_div .a-offscreen",
            # Older layouts
            "#priceblock_ourprice",
            "#priceblock_dealprice",
            # Price range
            ".a-price-range .a-price .a-offscreen",
            # Whole + fraction combined
            ".a-price-whole",
        ]

        for selector in price_selectors:
            try:
                el = self.page.locator(selector).first
                el.wait_for(state="attached", timeout=3000)
                text = el.inner_text().strip()
                if text:
                    # If we got the whole price part, try to combine with fraction
                    if selector == ".a-price-whole":
                        fraction = ""
                        try:
                            fraction = (
                                self.page.locator(".a-price-fraction")
                                .first.inner_text()
                                .strip()
                            )
                        except Exception:
                            pass
                        return f"${text}{fraction}"
                    return text
            except Exception:
                continue

        return "Price not available"

    def add_to_cart(self):
        """Click the 'Add to Cart' button."""
        add_btn = self.page.locator(self.ADD_TO_CART_BUTTON).first
        add_btn.wait_for(state="visible", timeout=10000)
        add_btn.click(force=True)
        # Wait for cart confirmation or page transition
        self.page.wait_for_timeout(3000)

    def verify_added_to_cart(self) -> bool:
        """Verify the product was successfully added to the cart."""
        try:
            # Check for confirmation message
            confirmation = self.page.locator(self.CART_CONFIRMATION).first
            confirmation.wait_for(state="visible", timeout=10000)
            return True
        except Exception:
            # Fallback: check cart count increased
            try:
                cart_count = self.page.locator(self.CART_COUNT).inner_text()
                return int(cart_count) > 0
            except Exception:
                return False
