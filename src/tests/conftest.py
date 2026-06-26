"""
Pytest Configuration

Cel:
    Centralna konfiguracja frameworka testowego.

Założenia:
    - udostępnia wspólne fixture'y
    - rejestruje moduły fixture
    - przechowuje konfigurację środowiska testowego
"""

import pytest
from playwright.sync_api import Page

from pages.home_page import HomePage
from pages.add_election_participant_dialog import (
    AddElectionParticipantDialog,
)
from utils.constants import (
    BACKEND_URL,
    FRONTEND_URL,
)

pytest_plugins = [
    "fixtures.api_fixtures",
]


@pytest.fixture(scope="session")
def frontend_url() -> str:
    return FRONTEND_URL


@pytest.fixture(scope="session")
def backend_url() -> str:
    return BACKEND_URL


@pytest.fixture
def home_page(page: Page) -> HomePage:
    return HomePage(page)

@pytest.fixture
def dialog(page) -> AddElectionParticipantDialog:
    return AddElectionParticipantDialog(page)

@pytest.fixture(scope="session")
def browser_context_args() -> dict[str, bool]:
    return {
        "ignore_https_errors": True,
    }


@pytest.fixture(scope="session")
def browser_type_launch_args() -> dict[str, bool]:
    return {
        "headless": True,
    }