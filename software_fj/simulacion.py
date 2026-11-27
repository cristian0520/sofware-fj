"""Simulacion de mas de 10 operaciones (validas e invalidas)."""
from .gestor import GestorSistema
from .logger import ARCHIVO_LOG, obtener_logger
from .servicios import AlquilerEquipo, AsesoriaEspecializada, ReservaSala

log = obtener_logger("software_fj.simulacion")


def ejecutar_simulacion() -> GestorSistema:
    g = GestorSistema()
    log.info("===== INICIO DE SIMULACION =====")

    print("\n- Clientes -")
    ana = g.registrar_cliente("ana maria gomez", "1094567890", "ana@correo.com", "3101234567")   # 1 valido
    g.registrar_cliente("Pedro", "123", "pedro@correo", "3001112233")                              # 2 invalido (doc)
    g.registrar_cliente("Luis Perez", "1098765432", "luis@correo.com", "abc123")                   # 3 invalido (telefono)
    carlos = g.registrar_cliente("Carlos Ruiz", "79845612", "carlos@correo.com", "3157778899")     # 4 valido
    g.registrar_cliente("Ana Duplicada", "1094567890", "otra@correo.com", "3101234567")            # 5 documento duplicado

    print("\n- Servicios -")
    sala = g.registrar_servicio(lambda: ReservaSala("Sala Ejecutiva", 50000, 25), "Sala Ejecutiva")        # 6 valido
    g.registrar_servicio(lambda: AlquilerEquipo("Proyector", -100, 2), "Proyector (tarifa negativa)")      # 7 invalido
    equipo = g.registrar_servicio(lambda: AlquilerEquipo("Portatil", 8000, 3), "Portatil")                  # 8 valido
    asesoria = g.registrar_servicio(lambda: AsesoriaEspecializada("Asesoria Cloud", 90000, "senior"), "Asesoria Cloud")  # 9 valido
    g.registrar_servicio(lambda: AsesoriaEspecializada("Asesoria X", 90000, "guru"), "Asesoria X (nivel invalido)")  # 10 invalido

    print("\n- Reservas -")
    r1 = g.crear_reserva(ana, sala, 3)                       # 11 exitosa
    g.confirmar_reserva(r1)                                   # 12
    g.procesar_reserva(r1, descuento="PROMO10")               # 13 con codigo de descuento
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
    g.cancelar_reserva(r4)                                    # 24 cancelacion valida
    g.cancelar_reserva(r4)                                    # 25 falla: ya cancelada
    g.procesar_reserva(r2)                                    # 26 falla: r2 es None

    print("\n- Resumen de reservas -")
    for reserva in g.reservas:
        print("  ", reserva)
    print(f"\nOperaciones exitosas: {g.exitos} | Fallidas controladas: {g.fallos}")
    print(f"Log de eventos y errores: {ARCHIVO_LOG}")
    log.info("===== FIN DE SIMULACION (exitos=%d, fallos=%d) =====", g.exitos, g.fallos)
    return g
