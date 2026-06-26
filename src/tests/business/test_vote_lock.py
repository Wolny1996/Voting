"""
Vote Lock Tests

Cel:
    Weryfikacja reguł blokujących wielokrotne głosowanie.

Założenia:
    - kandydat istnieje
    - dostępny jest co najmniej jeden voter
    - głos oddawany jest przez UI

Odpowiedzialność:
    Weryfikuje blokadę ponownego głosowania.
"""

import pytest

from utils.test_data import generate_unique_name


@pytest.mark.business
@pytest.mark.ui
def test_should_remove_voter_from_available_voters_after_voting(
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

    selected_voter = home_page.select_first_voter()
    home_page.select_candidate(candidate_name)
    home_page.cast_vote()

    # Assert

    assert (
        selected_voter
        not in home_page.get_available_voters()
    )