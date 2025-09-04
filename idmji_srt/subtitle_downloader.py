"""
Módulo para descargar subtítulos (.srt) en español de videos de YouTube.
"""

import yt_dlp
import os
import sys
from typing import Optional

# Agregar el directorio del paquete al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Importar usando importación absoluta
from logger import log_error, log_info, log_warning


def download_subtitle(video_url: str, output_path: str, video_title: str) -> Optional[str]:
    """
    Descarga los subtítulos en español de un video de YouTube.
    
    Args:
        video_url (str): URL del video de YouTube
        output_path (str): Ruta donde se guardará el archivo de subtítulos
        video_title (str): Título del video para el nombre del archivo
        
    Returns:
        Optional[str]: Ruta del archivo descargado o None si no se encontraron subtítulos
    """
    log_info(f"Descargando subtítulos para el video: {video_title}")
    
    # Configuración de yt-dlp para descargar subtítulos en español
    ydl_opts = {
        'writesubtitles': True,          # Descargar subtítulos
        'writeautomaticsub': True,       # Incluir subtítulos autogenerados
        'subtitleslangs': ['es'],        # Idioma: español
        'skip_download': True,           # No descargar el video
        'outtmpl': output_path,          # Plantilla de nombre de archivo
        'quiet': True,                   # Modo silencioso
        'no_warnings': True,             # Suprimir advertencias
        'subtitlesformat': 'srt',        # Formato de subtítulos: srt
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Extraer información del video
            info = ydl.extract_info(video_url, download=False)
            
            # Verificar si hay subtítulos en español
            if 'subtitles' in info and 'es' in info['subtitles']:
                # Descargar subtítulos generados por el usuario
                ydl.download([video_url])
                subtitle_file = f"{output_path}.es.srt"
                log_info(f"Subtítulos descargados: {subtitle_file}")
                return subtitle_file
            elif 'automatic_captions' in info and 'es' in info['automatic_captions']:
                # Descargar subtítulos autogenerados
                ydl.download([video_url])
                subtitle_file = f"{output_path}.es.srt"
                log_info(f"Subtítulos autogenerados descargados: {subtitle_file}")
                return subtitle_file
            else:
                # No hay subtítulos en español
                log_warning(f"No se encontraron subtítulos en español para el video: {video_title}")
                return None
                
    except Exception as e:
        log_error(f"Error al descargar subtítulos para el video {video_title}: {str(e)}")
        return None