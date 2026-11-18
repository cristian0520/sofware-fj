"""Clase abstracta que representa las entidades generales del sistema."""
from abc import ABC, abstractmethod
from itertools import count


class EntidadBase(ABC):
    """Entidad general: toda entidad tiene un identificador único y se puede describir."""

    _contadores: dict = {}  # un contador independiente por prefijo (CLI, SRV, RES)

    def __init__(self, prefijo: str):
        # Crea el contador del prefijo la primera vez que se usa
        contador = EntidadBase._contadores.setdefault(prefijo, count(1))
        self._id = f"{prefijo}-{next(contador):03d}"  # ej. CLI-001 (encapsulado)

    @property
    def id(self) -> str:
        """Identificador de solo lectura."""
        return self._id

    @abstractmethod
    def describir(self) -> str:
        """Cada entidad concreta debe describirse a sí misma."""

    def __str__(self) -> str:
        return self.describir()
