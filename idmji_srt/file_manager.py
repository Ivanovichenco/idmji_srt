"""
Módulo para organizar y gestionar los archivos descargados.
"""

import os
import re
import sys
from typing import Dict, Any

# Agregar el directorio del paquete al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Importar usando importación absoluta
from logger import log_error, log_info


def create_channel_directory_structure(channel_name: str) -> tuple[str, str]:
    """
    Crea la estructura de directorios para un canal.
    
    Args:
        channel_name (str): Nombre del canal
        
    Returns:
        tuple[str, str]: Rutas de las carpetas SRT y TXT
    """
    # Sanitizar el nombre del canal para usarlo como nombre de carpeta
    sanitized_channel_name = sanitize_filename(channel_name)
    
    # Crear la estructura de carpetas
    base_path = os.path.join("Descargas", sanitized_channel_name)
    srt_path = os.path.join(base_path, "SRT")
    txt_path = os.path.join(base_path, "TXT")
    
    # Crear los directorios si no existen
    os.makedirs(srt_path, exist_ok=True)
    os.makedirs(txt_path, exist_ok=True)
    
    log_info(f"Estructura de directorios creada para el canal: {sanitized_channel_name}")
    
    return srt_path, txt_path


def sanitize_filename(filename: str) -> str:
    """
    Sanitiza un nombre de archivo para que sea válido.
    
    Args:
        filename (str): Nombre de archivo original
        
    Returns:
        str: Nombre de archivo sanitizado
    """
    # Reemplazar caracteres no válidos en nombres de archivo
    sanitized = re.sub(r'[<>:"/\\|?*\x00-\x1F]', '_', filename)
    
    # Limitar la longitud del nombre de archivo
    max_length = 200
    if len(sanitized) > max_length:
        sanitized = sanitized[:max_length]
    
    # Eliminar espacios al inicio y al final
    sanitized = sanitized.strip()
    
    # Usar un nombre predeterminado si queda vacío
    if not sanitized:
        sanitized = "archivo"
    
    return sanitized


def add_metadata_header(file_path: str, video_info: Dict[str, Any]) -> None:
    """
    Agrega un encabezado con metadatos al archivo.
    
    Args:
        file_path (str): Ruta del archivo
        video_info (Dict[str, Any]): Información del video
    """
    try:
        # Leer el contenido actual del archivo
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Crear el encabezado con metadatos
        header = f"# Título: {video_info.get('title', 'Desconocido')}\n"
        header += f"# URL: {video_info.get('webpage_url', 'Desconocida')}\n"
        header += f"# Publicado: {video_info.get('upload_date', 'Desconocida')}\n"
        header += "---\n"
        
        # Escribir el encabezado seguido del contenido original
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(header + content)
            
        log_info(f"Metadatos agregados al archivo: {file_path}")
        
    except Exception as e:
        log_error(f"Error al agregar metadatos al archivo {file_path}: {str(e)}")