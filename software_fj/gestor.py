"""Gestor del sistema: administra listas internas y mantiene la app estable ante errores."""
from .cliente import Cliente
from .excepciones import ClienteInvalidoError, ErrorSoftwareFJ, ReservaInvalidaError
from .logger import obtener_logger
from .reserva import Reserva
from .servicios import Servicio

log = obtener_logger("software_fj.gestor")


class GestorSistema:
    """Sin base de datos: todo vive en listas en memoria."""

    def __init__(self):
        self._clientes: list[Cliente] = []
        self._servicios: list[Servicio] = []
        self._reservas: list[Reserva] = []
        self.exitos = 0
        self.fallos = 0

    @property
    def clientes(self):
        return tuple(self._clientes)  # copia inmutable: protege el encapsulamiento

    @property
    def servicios(self):
        return tuple(self._servicios)

    @property
    def reservas(self):
        return tuple(self._reservas)

    def _ejecutar(self, descripcion: str, funcion):
        """Ejecuta una operacion; si falla, registra el error y la app continua."""
        try:
            resultado = funcion()
        except ErrorSoftwareFJ as e:  # errores esperados del dominio
            self.fallos += 1
            log.error("%s -> %s: %s", descripcion, type(e).__name__, e)
            print(f"   [X] {descripcion}: {type(e).__name__}: {e}")
            return None
        except Exception as e:  # cualquier error inesperado tampoco detiene el sistema
            self.fallos += 1
            log.critical("%s -> error inesperado %s: %s", descripcion, type(e).__name__, e)
            print(f"   [X] {descripcion}: error inesperado ({type(e).__name__}): {e}")
            return None
        else:
            self.exitos += 1
            log.info("%s -> OK", descripcion)
            print(f"   [OK] {descripcion}")
            return resultado

    # ---------- operaciones publicas ----------
    def registrar_cliente(self, nombre, documento, correo, telefono):
        def op():
            if any(c.documento == str(documento).strip() for c in self._clientes):
                raise ClienteInvalidoError(f"Ya existe un cliente con documento {documento}.")
            cliente = Cliente(nombre, documento, correo, telefono)
            self._clientes.append(cliente)
            return cliente
        return self._ejecutar(f"Registrar cliente '{nombre}'", op)

    def registrar_servicio(self, fabrica, descripcion: str):
        """`fabrica` es una funcion que crea el servicio (asi los errores quedan controlados)."""
        def op():
            servicio = fabrica()
            self._servicios.append(servicio)
            return servicio
        return self._ejecutar(f"Registrar servicio {descripcion}", op)

    def crear_reserva(self, cliente, servicio, horas):
        def op():
            reserva = Reserva(cliente, servicio, horas)
            self._reservas.append(reserva)
            return reserva
        return self._ejecutar("Crear reserva", op)

    def confirmar_reserva(self, reserva):
        return self._ejecutar("Confirmar reserva", lambda: self._requerir(reserva).confirmar())

    def cancelar_reserva(self, reserva):
        return self._ejecutar("Cancelar reserva", lambda: self._requerir(reserva).cancelar())

    def procesar_reserva(self, reserva, impuesto=None, descuento=None):
        return self._ejecutar(
            "Procesar reserva",
            lambda: self._requerir(reserva).procesar(impuesto, descuento))

    @staticmethod
    def _requerir(reserva):
        """Evita operar sobre una reserva que no se pudo crear (None)."""
        if reserva is None:
            raise ReservaInvalidaError("La reserva no existe (la creacion fallo antes).")
        return reserva
