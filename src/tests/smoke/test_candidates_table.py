import pytest


@pytest.mark.smoke
@pytest.mark.ui
def test_should_display_created_candidate_in_candidates_table(
    home_page,
    candidates_client,
    candidate_name,
) -> None:
    response = candidates_client.add_candidate(candidate_name)

    assert response.status_code == 200

    home_page.open()

    assert home_page.has_candidate(candidate_name)


@pytest.mark.smoke
@pytest.mark.ui
def test_should_display_zero_votes_for_new_candidate(
    home_page,
    candidates_client,
    candidate_name,
) -> None:
    response = candidates_client.add_candidate(candidate_name)

    assert response.status_code == 200

    home_page.open()

    assert (
        home_page.get_candidate_vote_count(candidate_name)
        == 0
    )