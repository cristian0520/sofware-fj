"""Clase abstracta Servicio y tres servicios especializados (herencia y polimorfismo)."""
from abc import abstractmethod

from .entidad import EntidadBase
from .excepciones import (CalculoInconsistenteError, ParametroInvalidoError,
                          ServicioInvalidoError)
from .logger import obtener_logger

log = obtener_logger("software_fj.servicios")

IVA_DEFECTO = 0.19  # impuesto por defecto (19 %)
CODIGOS_DESCUENTO = {"PROMO10": 0.10, "PROMO20": 0.20, "ESTUDIANTE": 0.15}


class Servicio(EntidadBase):
    """Clase abstracta: define el contrato que deben cumplir todos los servicios."""

    def __init__(self, nombre: str, tarifa_por_hora: float):
        super().__init__("SRV")
        if not isinstance(nombre, str) or not nombre.strip():
            raise ServicioInvalidoError("El servicio requiere un nombre.")
        # bool es subclase de int, por eso se excluye explicitamente
        if isinstance(tarifa_por_hora, bool) or not isinstance(tarifa_por_hora, (int, float)) \
                or tarifa_por_hora <= 0:
            raise ServicioInvalidoError(f"Tarifa por hora invalida: {tarifa_por_hora!r}")
        self._nombre = nombre.strip()
        self._tarifa_por_hora = float(tarifa_por_hora)
        self._disponible = True

    # ---------- propiedades de solo lectura ----------
    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def tarifa_por_hora(self) -> float:
        return self._tarifa_por_hora

    @property
    def disponible(self) -> bool:
        return self._disponible

    def cambiar_disponibilidad(self, disponible: bool) -> None:
        """Activa o desactiva el servicio."""
        self._disponible = bool(disponible)

    # ---------- metodos abstractos (polimorfismo) ----------
    @abstractmethod
    def calcular_costo(self, horas: float) -> float:
        """Costo base del servicio para una duracion dada."""

    @abstractmethod
    def validar_parametros(self, horas: float) -> None:
        """Valida las reglas propias de cada servicio."""

    # ---------- validacion comun ----------
    @staticmethod
    def _validar_horas(horas) -> None:
        if horas is None:
            raise ParametroInvalidoError("Falta el parametro 'horas'.")
        if isinstance(horas, bool) or not isinstance(horas, (int, float)):
            raise ParametroInvalidoError(f"Las horas deben ser numericas, se recibio {horas!r}.")
        if horas <= 0:
            raise ParametroInvalidoError("Las horas deben ser mayores que cero.")

    # ---------- metodo "sobrecargado" ----------
    def calcular_costo_total(self, horas: float, impuesto: float = None, descuento=None) -> float:
        """Costo final. Python no tiene sobrecarga nativa; se emula con parametros opcionales:

        - calcular_costo_total(h)                      -> costo + IVA por defecto
        - calcular_costo_total(h, impuesto=0.0)        -> costo sin impuesto
        - calcular_costo_total(h, descuento=0.1)       -> descuento numerico (10 %)
        - calcular_costo_total(h, descuento="PROMO10") -> descuento por codigo
        """
        try:
            self.validar_parametros(horas)  # puede lanzar errores propios
            costo = self.calcular_costo(horas)
            impuesto = IVA_DEFECTO if impuesto is None else impuesto
            if isinstance(descuento, str):  # variante: codigo promocional
                if descuento.upper() not in CODIGOS_DESCUENTO:
                    raise ParametroInvalidoError(f"Codigo de descuento desconocido: {descuento!r}")
                descuento = CODIGOS_DESCUENTO[descuento.upper()]
            descuento = 0.0 if descuento is None else descuento  # variante: sin descuento
            if not (0 <= impuesto <= 1) or not (0 <= descuento <= 1):
                raise ParametroInvalidoError("Impuesto y descuento deben estar entre 0 y 1.")
            total = costo * (1 - descuento) * (1 + impuesto)
            if total < 0:
                raise CalculoInconsistenteError("El costo total resulto negativo.")
        except TypeError as e:  # encadenamiento: error generico -> error propio
            raise CalculoInconsistenteError("Tipos incompatibles en el calculo de costos.") from e
        else:
            log.debug("Costo calculado para %s: %.2f", self.id, total)
            return round(total, 2)
        finally:
            log.debug("Fin de calculo de costo para %s", self.id)

    def describir(self) -> str:
        estado = "disponible" if self._disponible else "NO disponible"
        return f"[{self.id}] {self._nombre} (${self._tarifa_por_hora:,.0f}/h, {estado})"


class ReservaSala(Servicio):
    """Reserva de salas: el costo depende de la capacidad (recargo por sala grande)."""

    def __init__(self, nombre: str, tarifa_por_hora: float, capacidad: int):
        super().__init__(nombre, tarifa_por_hora)
        if isinstance(capacidad, bool) or not isinstance(capacidad, int) or capacidad <= 0:
            raise ServicioInvalidoError("La capacidad de la sala debe ser un entero positivo.")
        self._capacidad = capacidad

    def validar_parametros(self, horas: float) -> None:
        self._validar_horas(horas)
        if horas > 12:
            raise ParametroInvalidoError("Una sala no puede reservarse mas de 12 horas.")

    def calcular_costo(self, horas: float) -> float:
        recargo = 1.2 if self._capacidad > 20 else 1.0  # 20 % mas si es sala grande
        return self._tarifa_por_hora * horas * recargo

    def describir(self) -> str:
        return f"Sala - {super().describir()} - Capacidad: {self._capacidad}"


class AlquilerEquipo(Servicio):
    """Alquiler de equipos: costo por unidad mas seguro del 5 %."""

    def __init__(self, nombre: str, tarifa_por_hora: float, cantidad: int = 1):
        super().__init__(nombre, tarifa_por_hora)
        if isinstance(cantidad, bool) or not isinstance(cantidad, int) or cantidad <= 0:
            raise ServicioInvalidoError("La cantidad de equipos debe ser un entero positivo.")
        self._cantidad = cantidad

    def validar_parametros(self, horas: float) -> None:
        self._validar_horas(horas)
        if horas > 72:
            raise ParametroInvalidoError("Un equipo no puede alquilarse mas de 72 horas.")

    def calcular_costo(self, horas: float) -> float:
        return self._tarifa_por_hora * horas * self._cantidad * 1.05  # seguro 5 %

    def describir(self) -> str:
        return f"Equipo - {super().describir()} - Unidades: {self._cantidad}"


class AsesoriaEspecializada(Servicio):
    """Asesoria: la tarifa se multiplica segun el nivel del asesor."""

    _NIVELES = {"junior": 1.0, "senior": 1.5, "experto": 2.0}

    def __init__(self, nombre: str, tarifa_por_hora: float, nivel: str = "junior"):
        super().__init__(nombre, tarifa_por_hora)
        if not isinstance(nivel, str) or nivel.lower() not in self._NIVELES:
            raise ServicioInvalidoError(f"Nivel de asesor invalido: {nivel!r}")
        self._nivel = nivel.lower()

    def validar_parametros(self, horas: float) -> None:
        self._validar_horas(horas)
        if horas > 8:
            raise ParametroInvalidoError("Una asesoria no puede superar 8 horas.")

    def calcular_costo(self, horas: float) -> float:
        return self._tarifa_por_hora * horas * self._NIVELES[self._nivel]

    def describir(self) -> str:
        return f"Asesoria - {super().describir()} - Nivel: {self._nivel}"
