"""Clase Cliente con validaciones robustas y datos personales encapsulados."""
import re

from .entidad import EntidadBase
from .excepciones import ClienteInvalidoError

_PATRON_CORREO = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")


class Cliente(EntidadBase):
    """Cliente de Software FJ. Los atributos son privados y se validan en los setters."""

    def __init__(self, nombre: str, documento: str, correo: str, telefono: str):
        super().__init__("CLI")
        # Se asignan mediante las propiedades para reutilizar las validaciones
        self.nombre = nombre
        self.documento = documento
        self.correo = correo
        self.telefono = telefono

    # ---------- nombre ----------
    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str) or len(valor.strip()) < 3:
            raise ClienteInvalidoError("El nombre debe ser texto de al menos 3 caracteres.")
        if any(c.isdigit() for c in valor):
            raise ClienteInvalidoError("El nombre no puede contener números.")
        self._nombre = valor.strip().title()

    # ---------- documento ----------
    @property
    def documento(self) -> str:
        return self._documento

    @documento.setter
    def documento(self, valor: str) -> None:
        valor = str(valor).strip() if valor is not None else ""
        if not valor.isdigit() or not 5 <= len(valor) <= 12:
            raise ClienteInvalidoError("El documento debe tener entre 5 y 12 dígitos.")
        self._documento = valor

    # ---------- correo ----------
    @property
    def correo(self) -> str:
        return self._correo

    @correo.setter
    def correo(self, valor: str) -> None:
        if not isinstance(valor, str) or not _PATRON_CORREO.match(valor.strip()):
            raise ClienteInvalidoError(f"Correo electrónico inválido: {valor!r}")
        self._correo = valor.strip().lower()

    # ---------- teléfono ----------
    @property
    def telefono(self) -> str:
        return self._telefono

    @telefono.setter
    def telefono(self, valor: str) -> None:
        valor = str(valor).strip() if valor is not None else ""
        if not valor.isdigit() or not 7 <= len(valor) <= 10:
            raise ClienteInvalidoError("El teléfono debe tener entre 7 y 10 dígitos.")
        self._telefono = valor

    def describir(self) -> str:
        return f"[{self.id}] {self.nombre} | Doc: {self.documento} | {self.correo} | Tel: {self.telefono}"
