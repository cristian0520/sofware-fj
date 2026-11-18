"""Simulación de más de 10 operaciones (válidas e inválidas)."""
from .gestor import GestorSistema
from .logger import ARCHIVO_LOG, obtener_logger
from .servicios import AlquilerEquipo, AsesoriaEspecializada, ReservaSala

log = obtener_logger("software_fj.simulacion")


def ejecutar_simulacion() -> GestorSistema:
    g = GestorSistema()
    log.info("===== INICIO DE SIMULACIÓN =====")

    print("\n— Clientes —")
    ana = g.registrar_cliente("ana maría gómez", "1094567890", "ana@correo.com", "3101234567")   # 1 válido
    g.registrar_cliente("Pedro", "123", "pedro@correo", "3001112233")                              # 2 inválido (doc)
    g.registrar_cliente("Luis Pérez", "1098765432", "luis@correo.com", "abc123")                   # 3 inválido (teléfono)
    carlos = g.registrar_cliente("Carlos Ruiz", "79845612", "carlos@correo.com", "3157778899")     # 4 válido
    g.registrar_cliente("Ana Duplicada", "1094567890", "otra@correo.com", "3101234567")            # 5 documento duplicado

    print("\n— Servicios —")
    sala = g.registrar_servicio(lambda: ReservaSala("Sala Ejecutiva", 50000, 25), "Sala Ejecutiva")        # 6 válido
    g.registrar_servicio(lambda: AlquilerEquipo("Proyector", -100, 2), "Proyector (tarifa negativa)")      # 7 inválido
    equipo = g.registrar_servicio(lambda: AlquilerEquipo("Portátil", 8000, 3), "Portátil")                  # 8 válido
    asesoria = g.registrar_servicio(lambda: AsesoriaEspecializada("Asesoría Cloud", 90000, "senior"), "Asesoría Cloud")  # 9 válido
    g.registrar_servicio(lambda: AsesoriaEspecializada("Asesoría X", 90000, "gurú"), "Asesoría X (nivel inválido)")  # 10 inválido

    print("\n— Reservas —")
    r1 = g.crear_reserva(ana, sala, 3)                       # 11 exitosa
    g.confirmar_reserva(r1)                                   # 12
    g.procesar_reserva(r1, descuento="PROMO10")               # 13 con código de descuento
    r2 = g.crear_reserva(carlos, asesoria, 20)                # 14 falla: > 8 horas
    r3 = g.crear_reserva(carlos, equipo, 10)                  # 15 exitosa
    g.procesar_reserva(r3)                                    # 16 falla: no confirmada
    g.confirmar_reserva(r3)                                   # 17
    g.procesar_reserva(r3, impuesto=0.0, descuento=0.2)       # 18 sin impuesto, 20 % desc.
    g.cancelar_reserva(r3)                                    # 19 falla: ya procesada
    equipo.cambiar_disponibilidad(False)
    g.crear_reserva(ana, equipo, 5)                           # 20 falla: servicio no disponible
    g.crear_reserva(None, sala, 2)                            # 21 falla: cliente inexistente
    r4 = g.crear_reserva(ana, asesoria, 2)                    # 22 exitosa
    g.procesar_reserva(r4, descuento="CODIGO_FALSO")          # 23 falla: pendiente
    g.cancelar_reserva(r4)                                    # 24 cancelación válida
    g.cancelar_reserva(r4)                                    # 25 falla: ya cancelada
    g.procesar_reserva(r2)                                    # 26 falla: r2 es None

    print("\n— Resumen de reservas —")
    for reserva in g.reservas:
        print("  ", reserva)
    print(f"\nOperaciones exitosas: {g.exitos} | Fallidas controladas: {g.fallos}")
    print(f"Log de eventos y errores: {ARCHIVO_LOG}")
    log.info("===== FIN DE SIMULACIÓN (éxitos=%d, fallos=%d) =====", g.exitos, g.fallos)
    return g
