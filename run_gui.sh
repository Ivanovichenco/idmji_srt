#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$SCRIPT_DIR/venv"

# Activar entorno virtual
source "$VENV_DIR/bin/activate"

# Verificar si Tkinter está disponible
if ! python -c "import tkinter" &> /dev/null; then
    echo "Error: Tkinter no está disponible. Instale python3-tk en su sistema."
    exit 1
fi

# Ejecutar la aplicación GUI
python -m idmji_srt.__main_gui__
