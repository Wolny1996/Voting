"""
Home Page

Cel:
    Reprezentuje główny ekran aplikacji Voting.

Założenia:
    Komunikacja odbywa się wyłącznie przez data-testid.

Odpowiedzialność:
    Udostępnia operacje wykonywane na ekranie głównym:
    - kandydaci
    - głosowanie
    - wyniki
"""

from playwright.sync_api import (
    Page,
    expect,
)

from utils.constants import FRONTEND_URL


class HomePage:
    def __init__(self, page: Page):
        self.page = page

    #
    # Page
    #

    def open(self) -> None:
        self.page.goto(FRONTEND_URL)
        self.wait_until_loaded()

    def wait_until_loaded(self) -> None:
        expect(
            self.page.get_by_test_id("vote-section-title")
        ).to_be_visible()

    def is_loaded(self) -> bool:
        return (
            self.page.get_by_test_id("voters-title").is_visible()
            and self.page.get_by_test_id("candidates-title").is_visible()
            and self.page.get_by_test_id("vote-section-title").is_visible()
        )

    #
    # Candidates
    #

    def click_add_candidate(self) -> None:
        self.page.get_by_test_id(
            "add-election_participant-button"
        ).click()

    def wait_for_candidate(
        self,
        candidate_name: str,
    ) -> None:
        expect(
            self.page.get_by_text(candidate_name)
        ).to_be_visible()

    def get_candidate_names(self) -> list[str]:
        return [
            (element.text_content() or "").strip()
            for element in self.page.get_by_test_id(
                "candidate-name"
            ).all()
        ]

    def has_candidate(
        self,
        candidate_name: str,
    ) -> bool:
        return candidate_name in self.get_candidate_names()

    def get_candidate_votes(self) -> list[int]:
        return [
            int((element.text_content() or "0").strip())
            for element in self.page.get_by_test_id(
                "candidate-votes"
            ).all()
        ]

    def get_candidate_vote_count(
        self,
        candidate_name: str,
    ) -> int:
        candidate_names = self.get_candidate_names()
        candidate_votes = self.get_candidate_votes()

        index = candidate_names.index(candidate_name)

        return candidate_votes[index]

    #
    # Voting Form
    #

    def is_voting_form_visible(self) -> bool:
        return self.page.get_by_test_id(
            "vote-form"
        ).is_visible()

    def is_voter_select_visible(self) -> bool:
        return self.page.get_by_test_id(
            "voter-select"
        ).is_visible()

    def is_candidate_select_visible(self) -> bool:
        return self.page.get_by_test_id(
            "candidate-select"
        ).is_visible()

    def is_cast_vote_button_visible(self) -> bool:
        return self.page.get_by_test_id(
            "cast-vote-button"
        ).is_visible()

    def open_candidate_dropdown(self) -> None:
        self.page.get_by_test_id(
            "candidate-select"
        ).click()

    def get_candidate_options(self) -> list[str]:
        self.open_candidate_dropdown()

        return [
            option.strip()
            for option in self.page.get_by_test_id(
                "candidate-option"
            ).all_text_contents()
        ]

    def has_candidate_option(
        self,
        candidate_name: str,
    ) -> bool:
        return candidate_name in self.get_candidate_options()

    def select_first_voter(self) -> str:
        self.page.get_by_test_id(
            "voter-select"
        ).click()

        voter_name = (
            self.page.get_by_test_id(
                "voter-option"
            )
            .first
            .text_content()
            .strip()
        )

        self.page.get_by_test_id(
            "voter-option"
        ).first.click()

        return voter_name

    def select_candidate(
        self,
        candidate_name: str,
    ) -> None:
        self.open_candidate_dropdown()

        self.page.get_by_role(
            "option",
            name=candidate_name,
        ).click()

    def cast_vote(self) -> None:
        with self.page.expect_response(
            lambda response: "voter-voted" in response.url
            and response.status == 200
        ):
            self.page.get_by_test_id(
                "cast-vote-button"
            ).click()

    #
    # Results / Vote Lock
    #

    def get_available_voters(self) -> list[str]:
        self.page.get_by_test_id(
            "voter-select"
        ).click()

        return [
            voter.strip()
            for voter in self.page.get_by_test_id(
                "voter-option"
            ).all_text_contents()
        ]