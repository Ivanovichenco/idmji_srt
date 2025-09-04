#!/usr/bin/env python3
"""
Módulo de interfaz gráfica para la aplicación idmji_srt.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
import os
import sys
from typing import List, Dict, Any

# Agregar el directorio del paquete al path
package_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, package_dir)

# Importar los módulos de la aplicación
from idmji_srt.channel_scraper import get_channel_videos
from idmji_srt.subtitle_downloader import download_subtitle
from idmji_srt.transcription_downloader import download_transcription
from idmji_srt.file_manager import create_channel_directory_structure, sanitize_filename, add_metadata_header
from idmji_srt.utils import clean_video_title


class IDMJISRTApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Descargador de Subtítulos y Transcripciones de YouTube")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Variables de estado
        self.is_downloading = False
        self.download_thread = None
        
        # Crear la interfaz
        self.create_widgets()
        
    def create_widgets(self):
        """Crear todos los elementos de la interfaz gráfica."""
        # Marco principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar el redimensionamiento
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Título
        title_label = ttk.Label(main_frame, text="Descargador de Subtítulos y Transcripciones de YouTube", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Campo de URL
        ttk.Label(main_frame, text="URL de canal o video:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.url_entry = ttk.Entry(main_frame, width=50)
        self.url_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 10), pady=5)
        self.url_entry.bind("<Return>", lambda event: self.start_download())
        
        # Botones
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=1, column=2, padx=(10, 0), pady=5)
        
        self.download_button = ttk.Button(button_frame, text="Descargar", command=self.start_download)
        self.download_button.pack(side=tk.LEFT, padx=(0, 5))
        
        self.stop_button = ttk.Button(button_frame, text="Detener", command=self.stop_download, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT)
        
        # Estado
        self.status_var = tk.StringVar(value="Listo")
        ttk.Label(main_frame, text="Estado:").grid(row=2, column=0, sticky=tk.W, pady=(10, 5))
        self.status_label = ttk.Label(main_frame, textvariable=self.status_var)
        self.status_label.grid(row=2, column=1, sticky=tk.W, pady=(10, 5))
        
        # Barra de progreso
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(main_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        # Etiqueta de porcentaje
        self.progress_label = ttk.Label(main_frame, text="0%")
        self.progress_label.grid(row=4, column=0, columnspan=3, pady=(0, 10))
        
        # Área de registro
        ttk.Label(main_frame, text="Registro de actividades:").grid(row=5, column=0, sticky=tk.W, pady=(10, 5))
        
        self.log_text = scrolledtext.ScrolledText(main_frame, height=20, state=tk.DISABLED)
        self.log_text.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Configurar el redimensionamiento del área de registro
        main_frame.rowconfigure(6, weight=1)
        
        # Botón para abrir carpeta de descargas
        self.open_folder_button = ttk.Button(main_frame, text="Abrir carpeta de descargas", 
                                            command=self.open_downloads_folder, state=tk.DISABLED)
        self.open_folder_button.grid(row=7, column=0, columnspan=3, pady=(10, 0))
        
    def log_message(self, message):
        """Agregar un mensaje al área de registro."""
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, f"> {message}\n")
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)
        
    def update_progress(self, value, message=None):
        """Actualizar la barra de progreso."""
        self.progress_var.set(value)
        self.progress_label.config(text=f"{int(value)}%")
        if message:
            self.status_var.set(message)
        
    def start_download(self):
        """Iniciar el proceso de descarga en un hilo separado."""
        if self.is_downloading:
            return
            
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showwarning("Advertencia", "Por favor, ingrese una URL válida.")
            return
            
        # Validar URL básica
        if not url.startswith("https://www.youtube.com/"):
            messagebox.showwarning("Advertencia", "Por favor, ingrese una URL válida de YouTube.")
            return
            
        self.is_downloading = True
        self.download_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.open_folder_button.config(state=tk.DISABLED)
        self.url_entry.config(state=tk.DISABLED)
        self.progress_var.set(0)
        self.progress_label.config(text="0%")
        self.status_var.set("Iniciando proceso...")
        
        # Iniciar el proceso de descarga en un hilo separado
        self.download_thread = threading.Thread(target=self.download_process, args=(url,))
        self.download_thread.daemon = True
        self.download_thread.start()
        
    def stop_download(self):
        """Detener el proceso de descarga."""
        self.is_downloading = False
        self.download_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.url_entry.config(state=tk.NORMAL)
        self.status_var.set("Proceso detenido por el usuario")
        self.log_message("Proceso detenido por el usuario")
        
    def open_downloads_folder(self):
        """Abrir la carpeta de descargas."""
        downloads_path = os.path.join(os.getcwd(), "Descargas")
        if os.path.exists(downloads_path):
            try:
                if os.name == 'nt':  # Windows
                    os.startfile(downloads_path)
                elif os.name == 'posix':  # macOS o Linux
                    os.system(f'xdg-open "{downloads_path}"')
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo abrir la carpeta de descargas: {str(e)}")
        else:
            messagebox.showinfo("Información", "La carpeta de descargas no existe aún.")
            
    def download_process(self, url):
        """Proceso principal de descarga."""
        try:
            self.log_message(f"Iniciando proceso para: {url}")
            self.update_progress(5, "Obteniendo lista de videos...")
            
            # Obtener la lista de videos
            videos = get_channel_videos(url)
            
            if not videos:
                self.log_message("No se encontraron videos para procesar")
                self.finish_download()
                return
                
            total_videos = len(videos)
            self.log_message(f"Se encontraron {total_videos} videos para procesar")
            
            # Obtener el nombre del canal (usamos el primer video como referencia)
            channel_name = videos[0].get('channel', 'Canal_Desconocido') if videos else 'Canal_Desconocido'
            
            # Crear la estructura de directorios
            srt_path, txt_path = create_channel_directory_structure(channel_name)
            
            # Procesar cada video
            for i, video in enumerate(videos, 1):
                if not self.is_downloading:
                    break
                    
                # Obtener información del video
                video_title = video.get('title', 'Titulo_Desconocido')
                video_url = video.get('url', '')
                
                if not video_url:
                    self.log_message(f"Video {i}/{total_videos} sin URL válida. Saltando...")
                    continue
                
                self.log_message(f"Procesando video {i}/{total_videos}: {video_title}")
                
                # Calcular progreso
                progress = (i / total_videos) * 90  # Dejamos 10% para finalizar
                self.update_progress(progress, f"Procesando video {i}/{total_videos}")
                
                # Sanitizar el nombre del archivo
                clean_title = clean_video_title(video_title)
                sanitized_title = sanitize_filename(clean_title)
                
                # Rutas de salida para subtítulos y transcripciones
                srt_output_path = os.path.join(srt_path, sanitized_title)
                txt_output_path = os.path.join(txt_path, sanitized_title)
                
                # Descargar subtítulos
                if self.is_downloading:
                    self.log_message(f"Descargando subtítulos para video {i}/{total_videos}")
                    subtitle_file = download_subtitle(video_url, srt_output_path, video_title)
                    if subtitle_file and os.path.exists(subtitle_file):
                        # Agregar metadatos al archivo de subtítulos
                        add_metadata_header(subtitle_file, video)
                
                # Descargar transcripción
                if self.is_downloading:
                    self.log_message(f"Descargando transcripción para video {i}/{total_videos}")
                    transcription_file = download_transcription(video_url, txt_output_path, video_title)
                    if transcription_file and os.path.exists(transcription_file):
                        # Agregar metadatos al archivo de transcripción
                        add_metadata_header(transcription_file, video)
                        
                self.log_message(f"Completado video {i}/{total_videos}")
                
            # Finalizar
            self.finish_download()
            
        except Exception as e:
            self.log_message(f"Error en el proceso de descarga: {str(e)}")
            self.finish_download()
            
    def finish_download(self):
        """Finalizar el proceso de descarga."""
        self.is_downloading = False
        self.download_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.url_entry.config(state=tk.NORMAL)
        self.update_progress(100, "Proceso completado")
        self.open_folder_button.config(state=tk.NORMAL)
        self.log_message("Proceso completado exitosamente")


def main():
    """Función principal para ejecutar la aplicación GUI."""
    root = tk.Tk()
    app = IDMJISRTApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()