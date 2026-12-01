"""Pytest fixtures for Organizer Buddy tests (tests in this folder only).

The driver fixture here replaces the root conftest.py's driver fixture for
tests in this folder, so they start on organizer.biz instead of the-internet.
The -H/--headed option comes from the root conftest.py.
"""

import os
from pathlib import Path

import pytest
from driver_manager import driver_manager

# the repository's .env file (git-ignored), for credentials that mustn't be committed
ENV_FILE = Path(__file__).resolve().parent.parent / ".env"


def read_env_file():
    """Return the KEY=value lines of the repository's .env file as a dict.

    Blank lines and lines starting with # are ignored, and quotes around a
    value are removed. Returns an empty dict if there's no .env file.
    """
    values = {}
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                values[key.strip()] = value.strip().strip('"').strip("'")
    return values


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


@pytest.fixture
def credentials():
    """Return the test account's (email, password) from ORGANIZER_EMAIL and ORGANIZER_PASSWORD.

    Each is read from the environment if set there, otherwise from the .env
    file. Skips the test if either is missing, so credentials never have to be
    written into the repository.
    """
    env_file = read_env_file()
    email = os.environ.get("ORGANIZER_EMAIL") or env_file.get("ORGANIZER_EMAIL")
    password = os.environ.get("ORGANIZER_PASSWORD") or env_file.get("ORGANIZER_PASSWORD")
    if email and password:
        return email, password
    else:
        pytest.skip("set ORGANIZER_EMAIL and ORGANIZER_PASSWORD (in .env or the environment) to run Organizer Buddy tests")
