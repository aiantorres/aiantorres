# Medilink

Proyecto base para ejecutar scripts y automatizar tareas/consultas vía API.

## Requisitos

- Python 3.11+

## Instalación rápida

```bash
cd medilink
python -m venv .venv
source .venv/bin/activate
pip install -e .
cp .env.example .env
```

Configura tus variables de entorno (`MEDILINK_BASE_URL`, `MEDILINK_API_KEY`, `MEDILINK_TIMEOUT`).

## Uso

### CLI

```bash
medilink pacientes --limit 25
medilink recordatorio PATIENT_ID "Control en 7 días"
```

### Script directo

```bash
python scripts/query_patients.py
```

## Estructura

- `src/medilink/config.py`: carga y validación de configuración.
- `src/medilink/client.py`: cliente HTTP base.
- `src/medilink/tasks.py`: tareas automatizables.
- `src/medilink/main.py`: CLI para operaciones comunes.
