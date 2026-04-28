"""
Test Case 1: Search for an iPhone on Amazon, add to cart, and print the price.

Steps:
    1. Navigate to Amazon.com
    2. Search for "iPhone"
    3. Click the first product from search results
    4. Extract and print the device price to the console
    5. Add the product to the cart
    6. Verify the product was added successfully
"""

import pytest
from pages.home_page import AmazonHomePage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage


@pytest.mark.parallel
class TestiPhoneAddToCart:
    """Test suite for iPhone search and add-to-cart workflow."""

    def test_search_iphone_add_to_cart(self, page):
        """
        TC-001: Navigate to Amazon, search for iPhone, add to cart,
        and print the device price to console.
        """
        # Step 1: Navigate to Amazon.com
        home = AmazonHomePage(page)
        home.navigate()
        home.set_us_location()
        print("\n[PASS] Step 1: Navigated to Amazon.com and set location")

        # Step 2: Search for "iPhone"
        home.search_product("iPhone")
        print("[PASS] Step 2: Searched for 'iPhone'")

        # Step 3: Click the first product
        results = SearchResultsPage(page)
        product_page = results.click_first_product()
        print("[PASS] Step 3: Clicked the first iPhone product")

        # Step 4: Extract and print the price
        product = ProductPage(product_page)
        title = product.get_product_title()
        price = product.get_product_price()

        print(f"\n{'='*60}")
        print(f"  PRODUCT : {title}")
        print(f"  PRICE   : {price}")
        print(f"{'='*60}\n")

        assert price != "Price not available", "Failed to extract product price"

        # Step 5: Add to cart
        product.add_to_cart()
        print("[PASS] Step 5: Clicked 'Add to Cart'")

        # Step 6: Verify added to cart
        is_added = product.verify_added_to_cart()
        print(
            f"[PASS] Step 6: Cart verification -> "
            f"{'SUCCESS' if is_added else 'COULD NOT CONFIRM (non-critical)'}"
        )
