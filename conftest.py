"""
Pytest configuration and shared fixtures for Amazon automation tests.
Supports both local Playwright execution and LambdaTest Cloud.
"""

import os
import pytest
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

load_dotenv()


def pytest_addoption(parser):
    """Add custom CLI options for test execution."""
    parser.addoption(
        "--platform",
        action="store",
        default="local",
        choices=["local", "lambdatest"],
        help="Execution platform: 'local' (default) or 'lambdatest'",
    )


# Disable pytest-playwright's built-in browser/page fixtures
# so we can use our own custom ones below.
@pytest.fixture(scope="session")
def browser_type_launch_args():
    return {
        "headless": False,
        "args": [
            "--disable-blink-features=AutomationControlled",
            "--start-maximized",
        ],
    }


@pytest.fixture(scope="session")
def browser_context_args():
    return {
        "viewport": {"width": 1920, "height": 1080},
        "user_agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/131.0.0.0 Safari/537.36"
        ),
    }
