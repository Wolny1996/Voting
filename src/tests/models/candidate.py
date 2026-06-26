"""
Candidate Domain Model

Cel:
    Reprezentuje kandydata w systemie Voting.

Założenia:
    Model odwzorowuje kontrakt Candidates API.

Odpowiedzialność:
    Przechowywanie danych kandydata oraz mapowanie
    odpowiedzi API na obiekt domenowy.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class Candidate:
    id: int
    full_name: str
    number_of_votes: int

    @classmethod
    def from_dict(cls, data: dict) -> "Candidate":
        return cls(
            id=data["id"],
            full_name=data["fullName"],
            number_of_votes=data["numberOfVotes"],
        )