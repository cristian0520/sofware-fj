"""Clase Reserva: integra cliente, servicio, duración y estado."""
from enum import Enum

from .cliente import Cliente
from .entidad import EntidadBase
from .excepciones import (ErrorSoftwareFJ, OperacionNoPermitidaError,
                          ReservaInvalidaError, ServicioNoDisponibleError)
from .logger import obtener_logger
from .servicios import Servicio

log = obtener_logger("software_fj.reserva")


class EstadoReserva(Enum):
    PENDIENTE = "Pendiente"
    CONFIRMADA = "Confirmada"
    CANCELADA = "Cancelada"
    PROCESADA = "Procesada"


class Reserva(EntidadBase):
    """Reserva de un servicio por parte de un cliente."""

    def __init__(self, cliente: Cliente, servicio: Servicio, horas: float):
        super().__init__("RES")
        try:
            if not isinstance(cliente, Cliente):
                raise ReservaInvalidaError("La reserva requiere un cliente válido.")
            if not isinstance(servicio, Servicio):
                raise ReservaInvalidaError("La reserva requiere un servicio válido.")
            if not servicio.disponible:
                raise ServicioNoDisponibleError(f"El servicio {servicio.id} no está disponible.")
            servicio.validar_parametros(horas)  # reglas propias de cada servicio
        except ErrorSoftwareFJ as e:  # encadenamiento: se conserva la causa original
            raise ReservaInvalidaError(f"No se pudo crear la reserva: {e}") from e
        self._cliente = cliente
        self._servicio = servicio
        self._horas = horas
        self._estado = EstadoReserva.PENDIENTE
        self._costo_final = None

    @property
    def cliente(self) -> Cliente:
        return self._cliente

    @property
    def servicio(self) -> Servicio:
        return self._servicio

    @property
    def horas(self) -> float:
        return self._horas

    @property
    def estado(self) -> EstadoReserva:
        return self._estado

    @property
    def costo_final(self):
        return self._costo_final

    def confirmar(self) -> None:
        """Pendiente -> Confirmada (verifica que el servicio siga disponible)."""
        if self._estado is not EstadoReserva.PENDIENTE:
            raise OperacionNoPermitidaError(
                f"No se puede confirmar una reserva en estado {self._estado.value}.")
        if not self._servicio.disponible:
            raise ServicioNoDisponibleError("El servicio dejó de estar disponible.")
        self._estado = EstadoReserva.CONFIRMADA
        log.info("Reserva %s confirmada", self.id)

    def cancelar(self) -> None:
        """Cancela reservas pendientes o confirmadas."""
        if self._estado in (EstadoReserva.CANCELADA, EstadoReserva.PROCESADA):
            raise OperacionNoPermitidaError(
                f"No se puede cancelar una reserva en estado {self._estado.value}.")
        self._estado = EstadoReserva.CANCELADA
        log.info("Reserva %s cancelada", self.id)

    def procesar(self, impuesto: float = None, descuento=None) -> float:
        """Confirmada -> Procesada, calculando el costo final (try/except/else/finally)."""
        try:
            if self._estado is not EstadoReserva.CONFIRMADA:
                raise OperacionNoPermitidaError("Solo se procesan reservas confirmadas.")
            total = self._servicio.calcular_costo_total(self._horas, impuesto, descuento)
        except ErrorSoftwareFJ as e:
            log.error("Fallo al procesar %s: %s", self.id, e)
            raise  # se propaga para que el gestor decida qué hacer
        else:  # solo si no hubo error
            self._costo_final = total
            self._estado = EstadoReserva.PROCESADA
            log.info("Reserva %s procesada. Total: %.2f", self.id, total)
            return total
        finally:  # se ejecuta siempre
            log.debug("Intento de procesamiento finalizado para %s", self.id)

    def describir(self) -> str:
        costo = f"${self._costo_final:,.2f}" if self._costo_final is not None else "pendiente"
        return (f"[{self.id}] {self._cliente.nombre} -> {self._servicio.nombre} | "
                f"{self._horas} h | {self._estado.value} | Total: {costo}")
