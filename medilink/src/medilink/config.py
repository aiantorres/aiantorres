from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(slots=True)
class MedilinkConfig:
    base_url: str
    api_key: str
    timeout: int = 30


def load_config() -> MedilinkConfig:
    """Carga configuración desde variables de entorno."""
    base_url = os.getenv("MEDILINK_BASE_URL", "").strip()
    api_key = os.getenv("MEDILINK_API_KEY", "").strip()
    timeout = int(os.getenv("MEDILINK_TIMEOUT", "30"))

    if not base_url:
        raise ValueError("Falta MEDILINK_BASE_URL en el entorno")
    if not api_key:
        raise ValueError("Falta MEDILINK_API_KEY en el entorno")

    return MedilinkConfig(base_url=base_url.rstrip("/"), api_key=api_key, timeout=timeout)
