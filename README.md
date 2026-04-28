# 🛒 Amazon Product Automation – Playwright + Python

Automated end-to-end test suite that searches for products on Amazon.com, adds them to the cart, and prints pricing to the console. Built with **Playwright** and **pytest**, using the **Page Object Model** design pattern.

---

## 📋 Test Cases

| ID     | Description                                                      |
|--------|------------------------------------------------------------------|
| TC-001 | Search for an **iPhone** on Amazon, add to cart, print the price |
| TC-002 | Search for a **Galaxy** device on Amazon, add to cart, print the price |

Both tests are configured for **parallel execution** using `pytest-xdist`.

---

## 🏗️ Project Structure

```
amazon-playwright-automation/
├── conftest.py                 # Pytest fixtures (local + LambdaTest)
├── pytest.ini                  # Pytest configuration
├── requirements.txt            # Python dependencies
├── .env.example                # LambdaTest credentials template
├── pages/                      # Page Object Model
│   ├── __init__.py
│   ├── home_page.py            # Amazon home page (navigation, search)
│   ├── search_results_page.py  # Search results (product selection)
│   └── product_page.py         # Product detail (price, add to cart)
└── tests/                      # Test suite
    ├── __init__.py
    ├── test_iphone.py           # TC-001: iPhone search & add to cart
    └── test_galaxy.py           # TC-002: Galaxy search & add to cart
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.9+** installed
- **pip** package manager

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/amazon-playwright-automation.git
cd amazon-playwright-automation
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright Browsers

```bash
playwright install chromium
```

---

## ▶️ Running the Tests

### Run All Tests (Sequential)

```bash
pytest -s
```

> The `-s` flag ensures `print()` output (product prices) is displayed in the console.

### 🔀 Run Tests in Parallel

```bash
pytest -s -n 2
```

> The `-n 2` flag uses **pytest-xdist** to execute both test cases simultaneously in 2 parallel workers.

### Run a Specific Test

```bash
# Run only the iPhone test
pytest tests/test_iphone.py -s

# Run only the Galaxy test
pytest tests/test_galaxy.py -s
```

---

## ☁️ Running on LambdaTest Cloud (Bonus)

### 1. Sign Up

Create a free account at [LambdaTest.com](https://www.lambdatest.com/).

### 2. Configure Credentials

Copy the example env file and add your credentials:

```bash
cp .env.example .env
```

Edit `.env`:
```
LT_USERNAME=your_lambdatest_username
LT_ACCESS_KEY=your_lambdatest_access_key
```

> You can find your credentials on the [LambdaTest Dashboard → Settings → Account Settings](https://accounts.lambdatest.com/detail/profile).

### 3. Run on LambdaTest

```bash
# Sequential
pytest -s --platform=lambdatest

# Parallel
pytest -s -n 2 --platform=lambdatest
```

Results will appear in your [LambdaTest Automation Dashboard](https://automation.lambdatest.com/).

---

## 🧪 Sample Console Output

```
tests/test_iphone.py::TestiPhoneAddToCart::test_search_iphone_add_to_cart
✅ Step 1: Navigated to Amazon.com
✅ Step 2: Searched for 'iPhone'
✅ Step 3: Clicked the first iPhone product

============================================================
📱 PRODUCT : Apple iPhone 15 Pro Max, 256GB, Black Titanium
💰 PRICE   : $1,199.00
============================================================

✅ Step 5: Clicked 'Add to Cart'
✅ Step 6: Cart verification → SUCCESS
PASSED
```

---

## 🛠️ Tech Stack

| Technology     | Purpose                              |
|----------------|--------------------------------------|
| Python 3.9+    | Programming language                 |
| Playwright     | Browser automation framework         |
| pytest         | Test runner and assertion framework   |
| pytest-xdist   | Parallel test execution              |
| python-dotenv  | Environment variable management      |
| LambdaTest     | Cloud-based cross-browser testing    |

---

## 📐 Design Decisions

- **Page Object Model (POM)**: Separates page interactions from test logic for maintainability.
- **Multi-Strategy Price Extraction**: Amazon uses varying layouts; the price extractor tries multiple CSS selectors to ensure reliability.
- **New Tab Handling**: Product clicks on Amazon may open in a new tab — handled gracefully in `SearchResultsPage`.
- **Anti-Detection**: Custom user-agent and disabled automation flags reduce bot detection on Amazon.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
