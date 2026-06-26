"""
Vote Counting Tests

Cel:
    Weryfikacja zliczania głosów.

Założenia:
    - kandydat istnieje
    - głos oddawany jest przez UI

Odpowiedzialność:
    Weryfikuje poprawne zwiększenie liczby głosów.
"""

import pytest

from utils.test_data import generate_unique_name


@pytest.mark.business
@pytest.mark.ui
def test_should_increment_candidate_vote_count(
    home_page,
    candidates_client,
    voters_client,
) -> None:
    candidate_name = generate_unique_name("Candidate")
    voter_name = generate_unique_name("Voter")

    candidates_client.add_candidate(candidate_name)
    voters_client.add_voter(voter_name)

    home_page.open()

    home_page.select_first_voter()
    home_page.select_candidate(candidate_name)
    home_page.cast_vote()

    candidate = candidates_client.get_candidate_by_name(
        candidate_name
    )

    assert candidate.number_of_votes == 1


@pytest.mark.business
@pytest.mark.ui
def test_should_display_updated_vote_count(
    home_page,
    candidates_client,
    voters_client,
) -> None:
    candidate_name = generate_unique_name("Candidate")
    voter_name = generate_unique_name("Voter")

    candidates_client.add_candidate(candidate_name)
    voters_client.add_voter(voter_name)

    home_page.open()

    home_page.select_first_voter()
    home_page.select_candidate(candidate_name)
    home_page.cast_vote()

    assert (
        home_page.get_candidate_vote_count(
            candidate_name
        )
        == 1
    )


@pytest.mark.business
@pytest.mark.ui
def test_should_count_multiple_votes_for_single_candidate(
    home_page,
    candidates_client,
    voters_client,
) -> None:
    candidate_name = generate_unique_name("Candidate")

    candidates_client.add_candidate(candidate_name)

    for _ in range(3):
        voters_client.add_voter(
            generate_unique_name("Voter")
        )

    home_page.open()

    for _ in range(3):
        home_page.select_first_voter()
        home_page.select_candidate(candidate_name)
        home_page.cast_vote()

    candidate = candidates_client.get_candidate_by_name(
        candidate_name
    )

    assert candidate.number_of_votes == 3

    assert (
        home_page.get_candidate_vote_count(
            candidate_name
        )
        == 3
    )


@pytest.mark.business
@pytest.mark.ui
def test_should_count_votes_for_multiple_candidates(
    home_page,
    candidates_client,
    voters_client,
) -> None:
    candidate_a = generate_unique_name("CandidateA")
    candidate_b = generate_unique_name("CandidateB")

    candidates_client.add_candidate(candidate_a)
    candidates_client.add_candidate(candidate_b)

    for _ in range(3):
        voters_client.add_voter(
            generate_unique_name("Voter")
        )

    home_page.open()

    vote_plan = [
        candidate_a,
        candidate_a,
        candidate_b,
    ]

    for candidate_name in vote_plan:
        home_page.select_first_voter()
        home_page.select_candidate(candidate_name)
        home_page.cast_vote()

    assert (
        candidates_client
        .get_candidate_by_name(candidate_a)
        .number_of_votes
        == 2
    )

    assert (
        candidates_client
        .get_candidate_by_name(candidate_b)
        .number_of_votes
        == 1
    )

    assert (
        home_page.get_candidate_vote_count(
            candidate_a
        )
        == 2
    )

    assert (
        home_page.get_candidate_vote_count(
            candidate_b
        )
        == 1
    )