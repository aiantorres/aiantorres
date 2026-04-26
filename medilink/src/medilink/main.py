from __future__ import annotations

import argparse
import json

from .client import MedilinkClient
from .config import load_config
from .tasks import crear_recordatorio, listar_pacientes


def main() -> None:
    parser = argparse.ArgumentParser(description="CLI básica de Medilink")
    sub = parser.add_subparsers(dest="command", required=True)

    pacientes_cmd = sub.add_parser("pacientes", help="Listar pacientes")
    pacientes_cmd.add_argument("--limit", type=int, default=20)

    reminder_cmd = sub.add_parser("recordatorio", help="Crear recordatorio")
    reminder_cmd.add_argument("patient_id")
    reminder_cmd.add_argument("message")

    args = parser.parse_args()

    config = load_config()
    client = MedilinkClient(config)

    if args.command == "pacientes":
        result = listar_pacientes(client, limit=args.limit)
    else:
        result = crear_recordatorio(client, patient_id=args.patient_id, message=args.message)

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
