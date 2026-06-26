import pytest

@pytest.mark.smoke
@pytest.mark.ui
def test_should_display_voting_form(
    home_page,
) -> None:
    home_page.open()

    assert home_page.is_voting_form_visible()
    assert home_page.is_voter_select_visible()
    assert home_page.is_candidate_select_visible()
    assert home_page.is_cast_vote_button_visible()