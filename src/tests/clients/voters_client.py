"""
Voters API Client

Cel:
    Zapewnia komunikację z endpointami Voters API.

Założenia:
    - wykorzystywany przez testy API
    - wykorzystywany przez testy Business
    - wykorzystywany przez testy E2E
    - przygotowuje dane testowe przez backend
    - nie zawiera asercji
    - nie zawiera logiki testowej

Odpowiedzialność:
    - pobieranie wyborców
    - dodawanie wyborców
    - oddawanie głosów
"""

from requests import Response

from clients.api_client import ApiClient


class VotersClient(ApiClient):
    """
    Klient odpowiedzialny za komunikację z Voters API.
    """

    GET_VOTERS_ENDPOINT = "api/Voters/get-voters"
    ADD_VOTER_ENDPOINT = "api/Voters/add-voter"
    CAST_VOTE_ENDPOINT = "api/Voters/voter-voted"

    def get_voters(self) -> Response:

        return self.get(self.GET_VOTERS_ENDPOINT)

    def add_voter(self, full_name: str) -> Response:

        payload = {
            "fullName": full_name
        }

        return self.post(
            self.ADD_VOTER_ENDPOINT,
            payload
        )

    def cast_vote(
        self,
        voter_id: int,
        candidate_id: int
    ) -> Response:

        payload = {
            "voterId": voter_id,
            "candidateId": candidate_id
        }

        return self.put(
            self.CAST_VOTE_ENDPOINT,
            payload
        )