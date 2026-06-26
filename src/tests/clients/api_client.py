"""
API Client Base

Cel:
    Dostarcza wspólną warstwę komunikacji z backendem Voting API.

Założenia:
    - wykorzystywany przez wszystkie klienty API
    - centralizuje konfigurację backend URL
    - centralizuje konfigurację HTTP
    - nie zawiera logiki biznesowej
    - nie zawiera asercji testowych
    URL backendu jest w jednym miejscu,
konfiguracja HTTPS jest w jednym miejscu,
późniejsze logowanie requestów będzie w jednym miejscu,
łatwiej będzie dodać metryki Prometheus.

Odpowiedzialność:
    - wykonywanie żądań GET
    - wykonywanie żądań POST
    - wykonywanie żądań PUT
    - obsługa odpowiedzi HTTP
"""

from typing import Any

import requests

from utils.constants import (
    BACKEND_URL,
    REQUEST_TIMEOUT_SECONDS,
)


class ApiClient:
    """
    Bazowy klient HTTP dla Voting API.
    """

    def __init__(self) -> None:
        self.base_url = BACKEND_URL
        self.session = requests.Session()

    def get(self, endpoint: str) -> requests.Response:

        return self.session.get(
            f"{self.base_url}/{endpoint}",
            verify=False,
            timeout=REQUEST_TIMEOUT_SECONDS
        )

    def post(
        self,
        endpoint: str,
        payload: dict[str, Any],
    ) -> requests.Response:

        return self.session.post(
            f"{self.base_url}/{endpoint}",
            json=payload,
            verify=False,
            timeout=REQUEST_TIMEOUT_SECONDS
        )

    def put(
        self,
        endpoint: str,
        payload: dict[str, Any],
    ) -> requests.Response:

        return self.session.put(
            f"{self.base_url}/{endpoint}",
            json=payload,
            verify=False,
            timeout=REQUEST_TIMEOUT_SECONDS
        )