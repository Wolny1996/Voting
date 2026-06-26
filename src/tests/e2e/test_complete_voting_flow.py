"""
Complete Voting Flow Tests

Cel:
    Weryfikacja kompletnego procesu głosowania.

Założenia:
    - frontend jest uruchomiony
    - backend jest uruchomiony
    - dane testowe tworzone są dynamicznie

Odpowiedzialność:
    Weryfikuje pełny przepływ:
    candidate -> vote -> results.
"""

import pytest

from utils.test_data import generate_unique_name


@pytest.mark.e2e
@pytest.mark.ui
def test_complete_voting_flow(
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

    # Assert API

    candidate = next(
        candidate
        for candidate in candidates_client.get_candidate_models()
        if candidate.full_name == candidate_name
    )

    assert candidate.number_of_votes == 1

    # Assert UI

    assert (
        home_page.get_candidate_vote_count(candidate_name)
        == 1
    )

    # Assert Vote Lock

    assert (
        selected_voter
        not in home_page.get_available_voters()
    )
