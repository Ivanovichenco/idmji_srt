#!/bin/bash

# Script de instalación para la aplicación idmji_srt

# Variables
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$SCRIPT_DIR/venv"

echo "Iniciando instalación de idmji_srt..."

# Verificar si Python 3 está instalado
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 no está instalado."
    exit 1
fi

echo "Python 3 encontrado."

# Verificar si pip está instalado
if ! command -v pip3 &> /dev/null; then
    echo "pip3 no encontrado. Intentando instalar..."
    sudo apt update
    sudo apt install python3-pip -y
fi

# Crear entorno virtual
echo "Creando entorno virtual..."
python3 -m venv "$VENV_DIR"

# Activar entorno virtual
echo "Activando entorno virtual..."
source "$VENV_DIR/bin/activate"

# Actualizar pip
echo "Actualizando pip..."
pip install --upgrade pip

# Instalar dependencias
echo "Instalando dependencias..."
pip install -r "$SCRIPT_DIR/requirements.txt"

# Instalar dependencias de desarrollo
echo "Instalando dependencias de desarrollo..."
pip install -r "$SCRIPT_DIR/requirements-dev.txt"

# Verificar si Tkinter está disponible
echo "Verificando Tkinter..."
if python3 -c "import tkinter" &> /dev/null; then
    echo "Tkinter está disponible en el sistema."
else
    echo "ADVERTENCIA: Tkinter no está disponible en el sistema."
    echo "Para usar la interfaz gráfica, instale Tkinter con:"
    echo "  sudo apt install python3-tk  # En Ubuntu/Debian"
    echo "  o el equivalente en su distribución Linux"
fi

# Crear script de ejecución
echo "Creando script de ejecución..."
cat > "$SCRIPT_DIR/run_gui.sh" << 'EOF'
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
EOF

chmod +x "$SCRIPT_DIR/run_gui.sh"

cat > "$SCRIPT_DIR/run_cli.sh" << 'EOF'
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$SCRIPT_DIR/venv"

# Activar entorno virtual
source "$VENV_DIR/bin/activate"

# Ejecutar la aplicación CLI
python -m idmji_srt "$@"
EOF

chmod +x "$SCRIPT_DIR/run_cli.sh"

echo "Instalación completada."
echo ""
echo "Para ejecutar la interfaz gráfica: ./run_gui.sh"
echo "Para ejecutar la interfaz de línea de comandos: ./run_cli.sh"
echo ""
echo "NOTA: Para usar la interfaz gráfica, asegúrese de tener Tkinter instalado en su sistema."
echo "      En Ubuntu/Debian: sudo apt install python3-tk"