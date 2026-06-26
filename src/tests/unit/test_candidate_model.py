"""
Candidate Model Tests

Cel:
    Weryfikacja mapowania modelu Candidate.

Założenia:
    - brak komunikacji z API
    - test jednostkowy

Odpowiedzialność:
    - weryfikacja metody from_dict
"""

from models.candidate import Candidate


def test_should_create_candidate_from_dictionary() -> None:
    # Arrange

    data = {
        "id": 1,
        "fullName": "John Smith",
        "numberOfVotes": 0,
    }

    # Act

    candidate = Candidate.from_dict(data)

    # Assert

    assert candidate.id == 1
    assert candidate.full_name == "John Smith"
    assert candidate.number_of_votes == 0