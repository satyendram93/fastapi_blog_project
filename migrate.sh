#!/usr/bin/env bash
# Helper script for running Alembic migrations

ACTION="upgrade"
TARGET="head"

if [ "$1" != "" ]; then
  ACTION="$1"
fi
if [ "$2" != "" ]; then
  TARGET="$2"
fi

PYTHON="./venv/bin/python"
if [ ! -x "$PYTHON" ]; then
  PYTHON="./venv/Scripts/python.exe"
fi

if [ ! -x "$PYTHON" ]; then
  echo "Python executable not found in venv." >&2
  exit 1
fi

case "$ACTION" in
  upgrade)
    "$PYTHON" -m alembic upgrade "$TARGET"
    ;;
  downgrade)
    "$PYTHON" -m alembic downgrade "$TARGET"
    ;;
  revision)
    "$PYTHON" -m alembic revision --autogenerate -m "$TARGET"
    ;;
  *)
    echo "Unknown action: $ACTION. Use upgrade, downgrade, or revision." >&2
    exit 1
    ;;
esac
