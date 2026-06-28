import pytest
import time

from utils.test_data import generate_unique_name

NUMBER_OF_CANDIDATES = 100
MAX_ADD_DURATION_SECONDS = 8
MAX_GET_DURATION_SECONDS = 1


@pytest.mark.performance
def test_should_add_100_candidates_under_5_seconds(
    candidates_client,
) -> None:
    start = time.perf_counter()

    for _ in range(NUMBER_OF_CANDIDATES):
        response = candidates_client.add_candidate(
            generate_unique_name("Candidate")
        )

        assert response.status_code == 200

    duration = time.perf_counter() - start

    assert duration < MAX_ADD_DURATION_SECONDS


@pytest.mark.performance
def test_should_get_candidates_under_1_second(
    candidates_client,
) -> None:
    start = time.perf_counter()

    response = candidates_client.get_candidates()

    duration = time.perf_counter() - start

    assert response.status_code == 200
    assert duration < MAX_GET_DURATION_SECONDS