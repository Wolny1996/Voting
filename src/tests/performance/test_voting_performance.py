import pytest
import time

from utils.test_data import generate_unique_name

NUMBER_OF_VOTES = 100
MAX_VOTING_DURATION_SECONDS = 10


@pytest.mark.performance
def test_should_process_100_votes_under_10_seconds(
    candidates_client,
    voters_client,
) -> None:
    candidate_name = generate_unique_name("Candidate")

    candidate_id = (
        candidates_client
        .add_candidate(candidate_name)
        .json()
    )

    voter_ids = []

    for _ in range(NUMBER_OF_VOTES):
        voter_id = (
            voters_client
            .add_voter(
                generate_unique_name("Voter")
            )
            .json()
        )

        voter_ids.append(voter_id)

    start = time.perf_counter()

    for voter_id in voter_ids:
        response = voters_client.cast_vote(
            voter_id,
            candidate_id,
        )

        assert response.status_code == 200

    duration = time.perf_counter() - start

    assert duration < MAX_VOTING_DURATION_SECONDS


@pytest.mark.performance
def test_should_return_correct_result_after_100_votes(
    candidates_client,
    voters_client,
) -> None:
    candidate_name = generate_unique_name("Candidate")

    candidate_id = (
        candidates_client
        .add_candidate(candidate_name)
        .json()
    )

    for _ in range(NUMBER_OF_VOTES):
        voter_id = (
            voters_client
            .add_voter(
                generate_unique_name("Voter")
            )
            .json()
        )

        response = voters_client.cast_vote(
            voter_id,
            candidate_id,
        )

        assert response.status_code == 200

    candidate = next(
        candidate
        for candidate in candidates_client.get_candidate_models()
        if candidate.id == candidate_id
    )

    assert candidate.number_of_votes == NUMBER_OF_VOTES