#!/usr/bin/env bash
# SE-Prozess Compliance Control - One-Command-Demo (Linux/macOS)
# Synthetic data, no API keys, no network after install.
set -euo pipefail
cd "$(dirname "$0")/.."

PY="${PYTHON:-python3}"
command -v "$PY" >/dev/null || { echo "Python 3.10+ nicht gefunden."; exit 1; }

if [ ! -x ".venv/bin/python" ]; then
  echo "Erstelle .venv und installiere Abhaengigkeiten (einmalig) ..."
  "$PY" -m venv .venv
  .venv/bin/python -m pip install -e .
fi

.venv/bin/python demo/run_demo.py "$@"
echo
echo "Fertig. Bericht: demo/output/demo-report.html"
