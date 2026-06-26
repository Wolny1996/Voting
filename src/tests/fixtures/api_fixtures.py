"""
API Fixtures

Cel:
    Dostarcza wspólne fixture wykorzystywane przez testy.

Założenia:
    - dane tworzone dynamicznie
    - brak zależności od danych seedowanych
"""

import pytest

from clients.candidates_client import CandidatesClient
from clients.voters_client import VotersClient
from utils.test_data import generate_unique_name


@pytest.fixture
def candidates_client() -> CandidatesClient:
    return CandidatesClient()


@pytest.fixture
def voters_client() -> VotersClient:
    return VotersClient()


@pytest.fixture
def candidate_name() -> str:
    return generate_unique_name("Candidate")


@pytest.fixture
def voter_name() -> str:
    return generate_unique_name("Voter")