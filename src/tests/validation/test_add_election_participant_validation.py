"""
Election Participant (Candidate/Voter) Validation Tests

Cel:
    Weryfikacja walidacji formularza dodawania kandydata.

Założenia:
    - frontend jest uruchomiony
    - backend jest uruchomiony

Odpowiedzialność:
    Weryfikacja komunikatów walidacyjnych formularza.
"""

import pytest
from playwright.sync_api import expect


@pytest.mark.validation
@pytest.mark.ui
def test_should_display_required_error_for_empty_election_participant_name(
    home_page,
    dialog,
) -> None:
    home_page.open()
    home_page.click_add_candidate()

    dialog.wait_until_open()
    dialog.enter_name("a")
    dialog.clear_name()
    dialog.click_dialog_title()

    error = dialog.required_error()

    expect(error).to_be_visible()
    expect(error).to_contain_text(
        "Full name is required"
    )


@pytest.mark.validation
@pytest.mark.ui
def test_should_display_minlength_error_for_short_election_participant_name(
    home_page,
    dialog,
) -> None:
    home_page.open()
    home_page.click_add_candidate()

    dialog.wait_until_open()
    dialog.enter_name("Abcd")
    dialog.click_dialog_title()

    error = dialog.minlength_error()

    expect(error).to_be_visible()
    expect(error).to_contain_text(
        "Minimum 5 characters"
    )


@pytest.mark.validation
@pytest.mark.ui
def test_should_display_maxlength_error_for_long_election_participant_name(
    home_page,
    dialog,
) -> None:
    home_page.open()
    home_page.click_add_candidate()

    dialog.wait_until_open()
    dialog.enter_name("A" * 201)
    dialog.click_dialog_title()

    error = dialog.maxlength_error()

    expect(error).to_be_visible()


@pytest.mark.validation
@pytest.mark.ui
def test_should_enable_save_for_valid_election_participant_name(
    home_page,
    dialog,
) -> None:
    home_page.open()
    home_page.click_add_candidate()

    dialog.wait_until_open()
    dialog.enter_name(
        "Valid Election Participant"
    )

    assert dialog.is_save_enabled()