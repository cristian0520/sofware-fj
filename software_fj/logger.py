"""Configuración del archivo de logs (único uso de archivos permitido)."""
import logging
from pathlib import Path

# Carpeta /logs en la raíz del proyecto
RUTA_LOGS = Path(__file__).resolve().parent.parent / "logs"
ARCHIVO_LOG = RUTA_LOGS / "software_fj.log"


def obtener_logger(nombre: str = "software_fj") -> logging.Logger:
    """Devuelve un logger que escribe eventos y errores en logs/software_fj.log."""
    logger = logging.getLogger(nombre)
    if logger.handlers:  # evita duplicar handlers si se llama varias veces
        return logger
    RUTA_LOGS.mkdir(exist_ok=True)  # crea la carpeta si no existe
    logger.setLevel(logging.DEBUG)
    manejador = logging.FileHandler(ARCHIVO_LOG, encoding="utf-8")
    formato = logging.Formatter("%(asctime)s | %(levelname)-8s | %(name)s | %(message)s")
    manejador.setFormatter(formato)
    logger.addHandler(manejador)
    logger.propagate = False  # no imprime en consola; solo al archivo
    return logger
