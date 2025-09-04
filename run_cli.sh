#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$SCRIPT_DIR/venv"

# Activar entorno virtual
source "$VENV_DIR/bin/activate"

# Ejecutar la aplicación CLI
python -m idmji_srt "$@"
