"""Excepciones personalizadas del sistema Software FJ.

Todas heredan de ErrorSoftwareFJ, de modo que el sistema pueda capturar
cualquier error propio con un solo `except ErrorSoftwareFJ`.
"""


class ErrorSoftwareFJ(Exception):
    """Excepcion base de la aplicacion."""


class ClienteInvalidoError(ErrorSoftwareFJ):
    """Se lanza cuando los datos de un cliente no son validos."""


class ServicioInvalidoError(ErrorSoftwareFJ):
    """Se lanza cuando los parametros de un servicio son invalidos."""


class ServicioNoDisponibleError(ErrorSoftwareFJ):
    """Se lanza cuando se intenta usar un servicio no disponible."""


class ParametroInvalidoError(ErrorSoftwareFJ):
    """Se lanza cuando falta un parametro o su valor no es aceptable."""


class ReservaInvalidaError(ErrorSoftwareFJ):
    """Se lanza cuando una reserva no puede crearse correctamente."""


class OperacionNoPermitidaError(ErrorSoftwareFJ):
    """Se lanza cuando se intenta una operacion que el estado no permite."""


class CalculoInconsistenteError(ErrorSoftwareFJ):
    """Se lanza cuando un calculo de costos produce un resultado incoherente."""
