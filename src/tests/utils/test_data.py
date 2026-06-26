"""
Test Data Factory

Cel:
    Generowanie unikalnych danych testowych.

Założenia:
    - dane tworzone dynamicznie
    - brak zależności od danych seedowanych
    - bezpieczne dla uruchomień równoległych
    - wykorzystywane przez testy API, Business i E2E

Odpowiedzialność:
    - generowanie unikalnych nazw kandydatów
    - generowanie unikalnych nazw wyborców
    - generowanie innych danych testowych w przyszłości
"""

from datetime import datetime
from uuid import uuid4


def generate_unique_name(prefix: str) -> str:

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    unique_part = uuid4().hex[:8]

    return f"{prefix}_{timestamp}_{unique_part}"