import pytest

from pages.add_election_participant_dialog import (
    AddElectionParticipantDialog,
)
from utils.test_data import generate_unique_name


@pytest.mark.smoke
@pytest.mark.ui
def test_should_add_candidate_using_ui(
    home_page,
    page,
) -> None:
    candidate_name = generate_unique_name("Candidate")

    dialog = AddElectionParticipantDialog(page)

    home_page.open()

    home_page.click_add_candidate()

    dialog.save_election_participant(candidate_name)

    home_page.wait_for_candidate(candidate_name)

    assert home_page.has_candidate(candidate_name)