"""
Candidates API Client

Cel:
    Zapewnia komunikację z endpointami Candidates API.

Założenia:
    - wykorzystywany przez testy API
    - wykorzystywany przez testy Business
    - wykorzystywany przez testy E2E
    - przygotowuje dane testowe przez backend
    - nie zawiera asercji
    - nie zawiera logiki testowej

Odpowiedzialność:
    - pobieranie kandydatów
    - dodawanie kandydatów
"""

from requests import Response

from clients.api_client import ApiClient
from models.candidate import Candidate


class CandidatesClient(ApiClient):

    GET_CANDIDATES_ENDPOINT = "api/Candidates/get-candidates"
    ADD_CANDIDATE_ENDPOINT = "api/Candidates/add-candidate"

    def get_candidates(self) -> Response:
        return self.get(
            self.GET_CANDIDATES_ENDPOINT
        )

    def get_candidate_models(self) -> list[Candidate]:
        response = self.get_candidates()

        return [
            Candidate.from_dict(item)
            for item in response.json()
        ]

    def get_candidate_by_name(
        self,
        candidate_name: str,
    ) -> Candidate:
        return next(
            candidate
            for candidate in self.get_candidate_models()
            if candidate.full_name == candidate_name
        )

    def add_candidate(
        self,
        full_name: str,
    ) -> Response:
        payload = {
            "fullName": full_name
        }

        return self.post(
            self.ADD_CANDIDATE_ENDPOINT,
            payload,
        )