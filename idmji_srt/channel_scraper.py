"""
Módulo para obtener la lista de videos de un canal de YouTube o lista de reproducción.
"""

import yt_dlp
import sys
import os
import subprocess
import json
import re
from typing import List, Dict, Any
from urllib.parse import urlparse

# Agregar el directorio del paquete al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Importar usando importación absoluta
from logger import log_error, log_info, log_warning


def validate_url(url: str) -> bool:
    """
    Valida si la URL es una URL de YouTube válida.
    
    Args:
        url (str): URL a validar
        
    Returns:
        bool: True si la URL es válida, False en caso contrario
    """
    try:
        parsed = urlparse(url)
        if parsed.scheme not in ('http', 'https'):
            return False
        if 'youtube.com' not in parsed.netloc and 'youtu.be' not in parsed.netloc:
            return False
        return True
    except Exception:
        return False


def normalize_youtube_url(url: str) -> str:
    """
    Normaliza la URL de YouTube para asegurar compatibilidad con yt-dlp.
    
    Args:
        url (str): URL de YouTube a normalizar
        
    Returns:
        str: URL normalizada
    """
    # Si es una URL corta de YouTube, convertirla a la forma larga
    if 'youtu.be/' in url:
        video_id = url.split('youtu.be/')[1].split('?')[0]
        return f"https://www.youtube.com/watch?v={video_id}"
    
    return url


def get_channel_videos(input_url: str) -> List[Dict[str, Any]]:
    """
    Obtiene la lista completa de videos de un canal de YouTube o lista de reproducción.
    
    Args:
        input_url (str): URL del canal de YouTube o lista de reproducción
        
    Returns:
        List[Dict[str, Any]]: Lista de diccionarios con la información de los videos
    """
    # Validar la URL
    if not validate_url(input_url):
        log_error(f"URL inválida: {input_url}")
        return []
    
    # Normalizar la URL
    url = normalize_youtube_url(input_url)
    log_info(f"Obteniendo lista de videos de: {url}")
    
    try:
        # Determinar el tipo de contenido basado en la URL
        if 'playlist' in url:
            log_info("Detectada lista de reproducción")
            playlist_flag = '--flat-playlist'
        else:
            log_info("Detectado canal o video individual")
            playlist_flag = '--flat-playlist'
        
        # Usar subprocess para ejecutar yt-dlp con las opciones correctas
        # Limitamos a 5 videos para pruebas
        result = subprocess.run(
            [sys.executable, "-m", "yt_dlp", "-j", playlist_flag, "--playlist-end", "5", url],
            capture_output=True,
            text=True,
            timeout=120  # Tiempo máximo de espera de 120 segundos
        )
        
        if result.returncode != 0:
            error_msg = result.stderr.strip() if result.stderr else "Error desconocido"
            log_error(f"Error al ejecutar yt-dlp: {error_msg}")
            return []
        
        # Procesar la salida línea por línea (cada línea es un JSON)
        videos = []
        for line in result.stdout.strip().split('\n'):
            if line.strip():  # Verificar que la línea no esté vacía
                try:
                    video_info = json.loads(line)
                    
                    # Verificar si es un video (no una lista de reproducción anidada)
                    if video_info.get('_type') == 'url' or 'id' in video_info:
                        # Crear un diccionario con la información relevante
                        video_data = {
                            'id': video_info.get('id', ''),
                            'title': video_info.get('title', 'Título desconocido'),
                            'url': f"https://www.youtube.com/watch?v={video_info.get('id', '')}",
                            'channel': video_info.get('channel', video_info.get('uploader', 'Canal desconocido')),
                            'upload_date': video_info.get('upload_date', ''),
                            'webpage_url': f"https://www.youtube.com/watch?v={video_info.get('id', '')}"
                        }
                        videos.append(video_data)
                except json.JSONDecodeError as e:
                    log_warning(f"Error al decodificar JSON: {str(e)}")
                    continue
        
        log_info(f"Se encontraron {len(videos)} videos")
        return videos
                
    except subprocess.TimeoutExpired:
        log_error("Tiempo de espera agotado al obtener los videos")
        return []
    except Exception as e:
        log_error(f"Error al obtener los videos de {url}: {str(e)}")
        return []

