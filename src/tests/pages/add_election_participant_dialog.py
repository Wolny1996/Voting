"""
Add Election Participant Dialog

Cel:
    Reprezentuje dialog dodawania kandydata lub wyborcy.

Założenia:
    Komunikacja odbywa się wyłącznie przez data-testid.
"""

from playwright.sync_api import (
    Locator,
    Page,
    expect,
)


class AddElectionParticipantDialog:
    def __init__(self, page: Page):
        self.page = page

    #
    # Actions
    #

    def enter_name(
        self,
        election_participant_name: str,
    ) -> None:
        self.page.get_by_test_id(
            "election-participant-name-input"
        ).fill(election_participant_name)

    def clear_name(self) -> None:
        self.page.get_by_test_id(
            "election-participant-name-input"
        ).clear()

    def click_dialog_title(self) -> None:
        self.page.get_by_test_id(
            "election-participant-dialog-title"
        ).click()

    def click_save(self) -> None:
        self.page.get_by_test_id(
            "election-participant-save-button"
        ).click()

    def click_close(self) -> None:
        self.page.get_by_test_id(
            "election-participant-close-button"
        ).click()

    def save_election_participant(
        self,
        election_participant_name: str,
    ) -> None:
        self.enter_name(election_participant_name)
        self.click_save()

    #
    # State
    #

    def wait_until_open(self) -> None:
        expect(
            self.page.get_by_test_id(
                "election-participant-dialog"
            )
        ).to_be_visible()

    def is_save_enabled(self) -> bool:
        return self.page.get_by_test_id(
            "election-participant-save-button"
        ).is_enabled()

    #
    # Validation
    #

    def required_error(self) -> Locator:
        return self.page.get_by_test_id(
            "election-participant-name-required-error"
        )

    def minlength_error(self) -> Locator:
        return self.page.get_by_test_id(
            "election-participant-name-minlength-error"
        )

    def maxlength_error(self) -> Locator:
        return self.page.get_by_test_id(
            "election-participant-name-maxlength-error"
        )