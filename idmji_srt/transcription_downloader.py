"""
Módulo para descargar transcripciones (.txt) de videos de YouTube.
"""

import yt_dlp
import os
import sys
import subprocess
import re
from typing import Optional

# Agregar el directorio del paquete al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Importar usando importación absoluta
from logger import log_error, log_info


def clean_vtt_content(vtt_content: str) -> str:
    """
    Limpia el contenido de un archivo VTT para obtener solo el texto.
    
    Args:
        vtt_content (str): Contenido del archivo VTT
        
    Returns:
        str: Texto limpio sin marcas de tiempo ni etiquetas
    """
    # Eliminar las primeras líneas del encabezado VTT
    lines = vtt_content.split('\n')
    cleaned_lines = []
    
    # Saltar el encabezado VTT
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        # Saltar líneas vacías y encabezado
        if not line or line.startswith('WEBVTT') or line.startswith('Kind:') or line.startswith('Language:'):
            i += 1
            continue
            
        # Saltar líneas de tiempo
        if '-->' in line:
            i += 1
            # Saltar la siguiente línea que contiene las etiquetas de tiempo
            if i < len(lines) and '<' in lines[i] and '>' in lines[i]:
                i += 1
            continue
            
        # Limpiar etiquetas de tiempo en línea
        cleaned_line = re.sub(r'<\d{2}:\d{2}:\d{2}\.\d{3}><c>', '', line)
        cleaned_line = re.sub(r'</c>', '', cleaned_line)
        cleaned_line = re.sub(r'<\d{2}:\d{2}:\d{2}\.\d{3}>', '', cleaned_line)
        
        # Agregar línea si no está vacía
        if cleaned_line.strip():
            cleaned_lines.append(cleaned_line.strip())
            
        i += 1
    
    # Unir las líneas con espacios y limpiar espacios múltiples
    text = ' '.join(cleaned_lines)
    text = re.sub(r'\s+', ' ', text)
    
    return text


def download_transcription(video_url: str, output_path: str, video_title: str) -> Optional[str]:
    """
    Descarga la transcripción de un video de YouTube en formato .txt.
    
    Args:
        video_url (str): URL del video de YouTube
        output_path (str): Ruta donde se guardará el archivo de transcripción
        video_title (str): Título del video para el nombre del archivo
        
    Returns:
        Optional[str]: Ruta del archivo descargado o None si ocurrió un error
    """
    log_info(f"Descargando transcripción para el video: {video_title}")
    
    try:
        # Usar subprocess para ejecutar yt-dlp con las opciones correctas
        # Descargar subtítulos en formato vtt primero
        result = subprocess.run(
            [sys.executable, "-m", "yt_dlp", 
             "--write-auto-subs", 
             "--sub-lang", "es",
             "--skip-download",
             "-o", f"{output_path}.%(ext)s",
             video_url],
            capture_output=True,
            text=True,
            timeout=120  # Tiempo máximo de espera de 120 segundos
        )
        
        if result.returncode != 0:
            error_msg = result.stderr.strip() if result.stderr else "Error desconocido"
            log_error(f"Error al ejecutar yt-dlp para transcripción: {error_msg}")
            return None
        
        # Verificar si se descargó el archivo de subtítulos
        vtt_file = f"{output_path}.es.vtt"
        txt_file = f"{output_path}.es.txt"
        
        if os.path.exists(vtt_file):
            # Leer el contenido del archivo VTT
            with open(vtt_file, 'r', encoding='utf-8') as f:
                vtt_content = f.read()
            
            # Limpiar el contenido para obtener solo el texto
            clean_text = clean_vtt_content(vtt_content)
            
            # Guardar el texto limpio en el archivo .txt
            with open(txt_file, 'w', encoding='utf-8') as f:
                f.write(clean_text)
            
            # Eliminar el archivo VTT original
            os.remove(vtt_file)
            
            log_info(f"Transcripción descargada: {txt_file}")
            return txt_file
        else:
            log_error(f"No se encontró el archivo de subtítulos para {video_title}")
            return None
                
    except subprocess.TimeoutExpired:
        log_error("Tiempo de espera agotado al descargar la transcripción")
        return None
    except Exception as e:
        log_error(f"Error al descargar transcripción para el video {video_title}: {str(e)}")
        return None