from __future__ import annotations

from typing import Any

from .client import MedilinkClient


def listar_pacientes(client: MedilinkClient, limit: int = 20) -> list[dict[str, Any]]:
    data = client.get("patients", params={"limit": limit})
    return data.get("items", [])


def crear_recordatorio(client: MedilinkClient, patient_id: str, message: str) -> dict[str, Any]:
    payload = {"patient_id": patient_id, "message": message}
    return client.post("reminders", payload)
