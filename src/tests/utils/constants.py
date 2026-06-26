"""
Test Environment Configuration

Cel:
    Centralne miejsce przechowywania konfiguracji środowiska testowego.

Założenia:
    - wszystkie adresy aplikacji definiowane są tutaj
    - brak hardcodowanych URL-i w testach
    - konfiguracja współdzielona przez API, UI i E2E
"""

import os

FRONTEND_URL = os.getenv(
    "FRONTEND_URL",
    "http://localhost:4200"
)

BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://localhost:5287"
)

REQUEST_TIMEOUT_SECONDS = 10