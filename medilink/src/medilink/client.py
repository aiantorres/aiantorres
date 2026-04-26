from __future__ import annotations

from typing import Any

import requests

from .config import MedilinkConfig


class MedilinkClient:
    def __init__(self, config: MedilinkConfig) -> None:
        self.config = config
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Authorization": f"Bearer {self.config.api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            }
        )

    def get(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        response = self.session.get(
            f"{self.config.base_url}/{path.lstrip('/')}", params=params, timeout=self.config.timeout
        )
        response.raise_for_status()
        return response.json()

    def post(self, path: str, payload: dict[str, Any]) -> dict[str, Any]:
        response = self.session.post(
            f"{self.config.base_url}/{path.lstrip('/')}", json=payload, timeout=self.config.timeout
        )
        response.raise_for_status()
        return response.json()
