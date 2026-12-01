"""Pytest fixtures for Organizer Buddy tests (tests in this folder only).

The driver fixture here replaces the root conftest.py's driver fixture for
tests in this folder, so they start on organizer.biz instead of the-internet.
The -H/--headed option comes from the root conftest.py.
"""

import pytest
from driver_manager import driver_manager


@pytest.fixture
def driver(request):
    """Start a browser on Organizer Buddy's login page, yield it, and quit it afterward.

    The browser is headless unless pytest is run with -H/--headed. While the
    test runs, the same browser is also available as driver_manager.driver.
    """
    driver = driver_manager.start(headed=request.config.getoption("--headed"))
    driver.get("https://organizer.biz/login")
    yield driver
    driver_manager.quit()
