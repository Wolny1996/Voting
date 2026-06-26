"""
Candidates API Tests

Cel:
    Weryfikacja działania Candidates API.

Założenia:
    - dane tworzone dynamicznie
    - brak zależności od danych seedowanych
    - testy korzystają z rzeczywistego backendu

Scenariusze:
    - dodanie kandydata
    - pobranie listy kandydatów
    - weryfikacja obecności nowego kandydata
"""

import pytest
from utils.test_data import generate_unique_name


@pytest.mark.api
def test_should_add_candidate_and_return_it_in_candidates_list(
    candidates_client,
    candidate_name,
) -> None:
    add_response = candidates_client.add_candidate(candidate_name)

    assert add_response.status_code == 200

    candidate_id = add_response.json()

    assert candidate_id > 0

    candidates = candidates_client.get_candidate_models()

    created_candidate = next(
        (
            candidate
            for candidate in candidates
            if candidate.id == candidate_id
        ),
        None,
    )

    assert created_candidate is not None
    assert created_candidate.full_name == candidate_name
    assert created_candidate.number_of_votes == 0


@pytest.mark.api
def test_should_add_multiple_candidates_and_return_unique_ids(
    candidates_client,
) -> None:
    candidate_ids = []

    for _ in range(3):
        response = candidates_client.add_candidate(
            generate_unique_name("Candidate")
        )

        assert response.status_code == 200

        candidate_id = response.json()

        assert candidate_id > 0

        candidate_ids.append(candidate_id)

    assert len(candidate_ids) == len(set(candidate_ids))

    returned_ids = {
        candidate.id
        for candidate in candidates_client.get_candidate_models()
    }

    for candidate_id in candidate_ids:
        assert candidate_id in returned_ids


@pytest.mark.api
def test_should_create_candidate_with_zero_votes(
    candidates_client,
    candidate_name,
) -> None:
    add_response = candidates_client.add_candidate(candidate_name)

    assert add_response.status_code == 200

    candidate_id = add_response.json()

    candidate = next(
        (
            candidate
            for candidate in candidates_client.get_candidate_models()
            if candidate.id == candidate_id
        ),
        None,
    )

    assert candidate is not None
    assert candidate.number_of_votes == 0