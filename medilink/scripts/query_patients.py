#!/usr/bin/env python3
"""Script simple para consultar pacientes de Medilink."""

from medilink.client import MedilinkClient
from medilink.config import load_config
from medilink.tasks import listar_pacientes


def run() -> None:
    client = MedilinkClient(load_config())
    patients = listar_pacientes(client, limit=10)
    for patient in patients:
        print(f"- {patient.get('id')}: {patient.get('name')}")


if __name__ == "__main__":
    run()
