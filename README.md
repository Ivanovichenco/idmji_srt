# idmji_srt - Descargador de Subtítulos y Transcripciones de YouTube

## Descripción

idmji_srt es una aplicación de escritorio en Python que permite descargar masivamente archivos de subtítulos (.srt) y transcripciones de audio (.txt) de todos los videos pertenecientes a canales de YouTube específicos. Los canales objetivo son "Iglesia de Dios Ministerial de Jesucristo Internacional" y "Maria Luisa Piraquive".

## Características

- Descarga de subtítulos en español (autogenerados o creados por el usuario)
- Descarga de transcripciones de audio en formato .txt
- Organización automática de archivos en estructura de carpetas
- Inclusión de metadatos en los archivos descargados
- Interfaz de línea de comandos (CLI) y gráfica (GUI)

## Requisitos del Sistema

- Python 3.7 o superior
- Sistema operativo Linux, macOS o Windows

## Instalación

### Método 1: Script de instalación automática

1. Ejecute el script de instalación:
   ```bash
   ./install.sh
   ```

2. El script creará un entorno virtual e instalará todas las dependencias necesarias.

### Método 2: Instalación manual

1. Cree un entorno virtual:
   ```bash
   python3 -m venv venv
   ```

2. Active el entorno virtual:
   ```bash
   source venv/bin/activate  # En Linux/macOS
   # o
   venv\Scripts\activate     # En Windows
   ```

3. Actualice pip:
   ```bash
   pip install --upgrade pip
   ```

4. Instale las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

5. Instale las dependencias de desarrollo (incluyendo PyInstaller):
   ```bash
   pip install -r requirements-dev.txt
   ```

6. Instale Tkinter (si no está disponible):
   ```bash
   # En Ubuntu/Debian:
   sudo apt install python3-tk
   
   # En otras distribuciones Linux, use el gestor de paquetes correspondiente
   ```

## Uso

### Interfaz Gráfica (GUI)

Ejecute el script de GUI:
```bash
./run_gui.sh
```

O manualmente:
```bash
source venv/bin/activate
python -m idmji_srt.__main_gui__
```

### Interfaz de Línea de Comandos (CLI)

Ejecute el script de CLI:
```bash
./run_cli.sh "URL_DEL_CANAL"
```

O manualmente:
```bash
source venv/bin/activate
python -m idmji_srt "URL_DEL_CANAL"
```

Ejemplo:
```bash
./run_cli.sh "https://www.youtube.com/@MariaLuisaPiraquive"
```

## Estructura de Archivos Generados

```
Descargas/
└── Nombre_del_Canal/
    ├── SRT/
    │   ├── video_1_titulo.srt
    │   └── video_2_titulo.srt
    └── TXT/
        ├── video_1_titulo.txt
        └── video_2_titulo.txt
```

## Formato de los Archivos

Cada archivo descargado (.srt y .txt) incluye un encabezado con metadatos:

```
# Título: [Título Completo del Video]
# URL: [URL del Video]
# Publicado: [Fecha de Publicación]
---
[Contenido del archivo]
```

## Creación de Ejecutable (Opcional)

Si desea crear un ejecutable independiente de la aplicación, puede usar PyInstaller:

1. Asegúrese de tener Tkinter instalado en su sistema:
   ```bash
   sudo apt install python3-tk  # En Ubuntu/Debian
   ```

2. Cree el ejecutable:
   ```bash
   source venv/bin/activate
   pyinstaller --noconfirm --onedir --windowed --name "idmji_srt" "idmji_srt/__main_gui__.py"
   ```

3. El ejecutable se generará en el directorio `dist/`.

**Nota**: La creación de ejecutables puede tener problemas de compatibilidad en diferentes sistemas. Se recomienda usar la aplicación con el entorno virtual.

## Solución de Problemas

### Error: "ModuleNotFoundError: No module named 'tkinter'"

Instale el paquete tkinter:
```bash
sudo apt install python3-tk  # En Ubuntu/Debian
```

### Error: "HTTP Error 429: Too Many Requests"

Este error ocurre cuando se excede el límite de solicitudes a YouTube. Espere unos minutos y vuelva a intentarlo.

## Licencia

Este proyecto está licenciado bajo la Licencia MIT - vea el archivo LICENSE para más detalles.