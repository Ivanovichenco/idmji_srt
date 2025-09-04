"""
Módulo con funciones auxiliares y de utilidad.
"""

import re
import os
import sys
from datetime import datetime

# Agregar el directorio del paquete al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def format_date(date_string: str) -> str:
    """
    Formatea una fecha de YouTube (YYYYMMDD) a un formato más legible.
    
    Args:
        date_string (str): Fecha en formato YYYYMMDD
        
    Returns:
        str: Fecha formateada como DD/MM/YYYY
    """
    if not date_string or len(date_string) != 8:
        return "Fecha desconocida"
    
    try:
        year = int(date_string[:4])
        month = int(date_string[4:6])
        day = int(date_string[6:8])
        
        date_obj = datetime(year, month, day)
        return date_obj.strftime("%d/%m/%Y")
    except ValueError:
        return "Fecha desconocida"


def clean_video_title(title: str) -> str:
    """
    Limpia el título de un video para usarlo en nombres de archivo.
    
    Args:
        title (str): Título original del video
        
    Returns:
        str: Título limpio
    """
    # Eliminar caracteres que pueden causar problemas en nombres de archivo
    cleaned = re.sub(r'[<>:"/\\|?*\x00-\x1F]', '', title)
    
    # Limitar la longitud
    max_length = 100
    if len(cleaned) > max_length:
        cleaned = cleaned[:max_length]
    
    # Eliminar espacios al inicio y al final
    cleaned = cleaned.strip()
    
    return cleaned if cleaned else "video_sin_titulo"