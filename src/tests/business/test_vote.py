"""
Vote Tests

Cel:
    Weryfikacja procesu oddawania głosu.

Założenia:
    - frontend jest uruchomiony
    - backend jest uruchomiony
    - kandydat istnieje

Odpowiedzialność:
    Weryfikuje możliwość oddania głosu.
"""

import pytest

from utils.test_data import generate_unique_name


@pytest.mark.business
@pytest.mark.ui
def test_should_cast_vote_for_candidate(
    home_page,
    candidates_client,
    voters_client,
) -> None:
    # Arrange

    candidate_name = generate_unique_name("Candidate")
    voter_name = generate_unique_name("Voter")

    candidates_client.add_candidate(candidate_name)
    voters_client.add_voter(voter_name)

    # Act

    home_page.open()

    home_page.select_first_voter()
    home_page.select_candidate(candidate_name)
    home_page.cast_vote()

    # Assert

    assert home_page.is_cast_vote_button_visible()