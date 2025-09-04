"""
Módulo para el registro de logs y errores.
"""

import logging
import os
from datetime import datetime


# Configurar el logger
def setup_logger() -> None:
    """Configura el sistema de logging para la aplicación."""
    # Crear el directorio de logs si no existe
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    
    # Configurar el formato del log
    log_format = "%(asctime)s - %(levelname)s - %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"
    
    # Configurar el archivo de log con la fecha actual
    log_filename = os.path.join(log_dir, f"log_{datetime.now().strftime('%Y%m%d')}.txt")
    
    # Configurar el logger
    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        datefmt=date_format,
        handlers=[
            logging.FileHandler(log_filename, encoding='utf-8'),
            logging.StreamHandler()  # También mostrar en consola
        ]
    )


def log_info(message: str) -> None:
    """Registra un mensaje de información."""
    logging.info(message)


def log_warning(message: str) -> None:
    """Registra un mensaje de advertencia."""
    logging.warning(message)


def log_error(message: str) -> None:
    """Registra un mensaje de error."""
    logging.error(message)


# Configurar el logger al importar el módulo
setup_logger()