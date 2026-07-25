#!/usr/bin/env bash
# Docker entrypoint for the FastAPI app
set -e

python -m alembic upgrade head

exec uvicorn main:app --host 0.0.0.0 --port 8000

