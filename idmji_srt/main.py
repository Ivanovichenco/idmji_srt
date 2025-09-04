"""
Punto de entrada de la aplicación CLI.
"""

import argparse
import sys
import os
from typing import List

# Agregar el directorio del paquete al path
package_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, package_dir)

# Importar los módulos usando importación absoluta
from channel_scraper import get_channel_videos
from subtitle_downloader import download_subtitle
from transcription_downloader import download_transcription
from file_manager import create_channel_directory_structure, sanitize_filename, add_metadata_header
from logger import log_info, log_error, log_warning
from utils import clean_video_title


def main() -> None:
    """Función principal de la aplicación."""
    # Configurar el parser de argumentos
    parser = argparse.ArgumentParser(
        description="Descargador de subtítulos y transcripciones de canales de YouTube"
    )
    parser.add_argument(
        "channel_url",
        help="URL del canal de YouTube"
    )
    
    # Parsear los argumentos
    args = parser.parse_args()
    
    try:
        # Obtener la lista de videos del canal
        log_info(f"Iniciando proceso para el canal: {args.channel_url}")
        videos = get_channel_videos(args.channel_url)
        
        if not videos:
            log_error("No se encontraron videos en el canal")
            sys.exit(1)
        
        # Obtener el nombre del canal (usamos el primer video como referencia)
        channel_name = videos[0].get('channel', 'Canal_Desconocido') if videos else 'Canal_Desconocido'
        
        # Crear la estructura de directorios
        srt_path, txt_path = create_channel_directory_structure(channel_name)
        
        # Procesar cada video
        total_videos = len(videos)
        log_info(f"Se encontraron {total_videos} videos para procesar")
        
        for i, video in enumerate(videos, 1):
            try:
                # Obtener información del video
                video_title = video.get('title', 'Titulo_Desconocido')
                video_url = video.get('url', '')
                
                if not video_url:
                    log_warning(f"Video {i}/{total_videos} sin URL válida. Saltando...")
                    continue
                
                log_info(f"Procesando video {i}/{total_videos}: {video_title}")
                
                # Sanitizar el nombre del archivo
                clean_title = clean_video_title(video_title)
                sanitized_title = sanitize_filename(clean_title)
                
                # Rutas de salida para subtítulos y transcripciones
                srt_output_path = os.path.join(srt_path, sanitized_title)
                txt_output_path = os.path.join(txt_path, sanitized_title)
                
                # Descargar subtítulos
                subtitle_file = download_subtitle(video_url, srt_output_path, video_title)
                if subtitle_file and os.path.exists(subtitle_file):
                    # Agregar metadatos al archivo de subtítulos
                    add_metadata_header(subtitle_file, video)
                
                # Descargar transcripción
                transcription_file = download_transcription(video_url, txt_output_path, video_title)
                if transcription_file and os.path.exists(transcription_file):
                    # Agregar metadatos al archivo de transcripción
                    add_metadata_header(transcription_file, video)
                    
            except Exception as e:
                log_error(f"Error al procesar el video {i}/{total_videos} ({video_title}): {str(e)}")
                continue
        
        log_info("Proceso completado exitosamente")
        
    except Exception as e:
        log_error(f"Error crítico en la aplicación: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()