"""Pruebas unitarias basicas. Ejecutar con: python -m unittest discover tests"""
import unittest

from software_fj.cliente import Cliente
from software_fj.excepciones import (ClienteInvalidoError, OperacionNoPermitidaError,
                                     ParametroInvalidoError, ReservaInvalidaError)
from software_fj.reserva import EstadoReserva, Reserva
from software_fj.servicios import AlquilerEquipo, AsesoriaEspecializada, ReservaSala


class PruebasSistema(unittest.TestCase):
    def setUp(self):
        self.cliente = Cliente("Ana Gomez", "1094567890", "ana@correo.com", "3101234567")
        self.sala = ReservaSala("Sala", 50000, 25)

    def test_cliente_invalido(self):
        with self.assertRaises(ClienteInvalidoError):
            Cliente("Ana", "12", "mal", "x")

    def test_costo_polimorfico(self):
        self.assertEqual(self.sala.calcular_costo(2), 120000)  # 50000*2*1.2
        self.assertEqual(AlquilerEquipo("E", 1000, 2).calcular_costo(1), 2100)
        self.assertEqual(AsesoriaEspecializada("A", 1000, "senior").calcular_costo(2), 3000)

    def test_sobrecarga_costo_total(self):
        self.assertEqual(self.sala.calcular_costo_total(1, impuesto=0.0), 60000)
        self.assertEqual(self.sala.calcular_costo_total(1, 0.0, "PROMO10"), 54000)

    def test_codigo_invalido(self):
        with self.assertRaises(ParametroInvalidoError):
            self.sala.calcular_costo_total(1, descuento="NOEXISTE")

    def test_flujo_reserva(self):
        r = Reserva(self.cliente, self.sala, 2)
        with self.assertRaises(OperacionNoPermitidaError):
            r.procesar()
        r.confirmar()
        r.procesar()
        self.assertEqual(r.estado, EstadoReserva.PROCESADA)

    def test_reserva_horas_invalidas(self):
        with self.assertRaises(ReservaInvalidaError):
            Reserva(self.cliente, self.sala, 0)


if __name__ == "__main__":
    unittest.main()
