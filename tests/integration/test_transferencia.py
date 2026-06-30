"""
Prueba de integración: circuito operativo completo de transferencia entre
dos cuentas, usando Cuenta + ServicioTransferencias en conjunto (no se
mockea nada: se prueba la colaboración real entre las clases).
"""
import pytest
from src.banca.modelos import Cuenta, Cliente
from src.banca.servicios import ServicioTransferencias
from src.banca.excepciones import SaldoInsuficienteError


@pytest.fixture
def cuentas():
    origen = Cuenta(numero="C-001", titular=Cliente("11111111", "Lautaro"), saldo=1000.0)
    destino = Cuenta(numero="C-002", titular=Cliente("22222222", "Matías"), saldo=500.0)
    return origen, destino


class TestCircuitoTransferencia:
    """Circuito operativo: transferir dinero de una cuenta a otra."""

    def test_transferencia_exitosa_actualiza_ambos_saldos(self, cuentas):
        origen, destino = cuentas
        servicio = ServicioTransferencias()

        servicio.transferir(origen, destino, 300.0)

        assert origen.saldo == 700.0
        assert destino.saldo == 800.0

    def test_transferencia_exitosa_queda_registrada_en_el_log(self, cuentas):
        origen, destino = cuentas
        servicio = ServicioTransferencias()

        servicio.transferir(origen, destino, 300.0)

        assert servicio.log_transferencias == [
            {"origen": "C-001", "destino": "C-002", "monto": 300.0}
        ]

    def test_transferencia_con_fondos_insuficientes_no_afecta_ninguna_cuenta(self, cuentas):
        origen, destino = cuentas
        servicio = ServicioTransferencias()
        saldo_origen_previo = origen.saldo
        saldo_destino_previo = destino.saldo

        with pytest.raises(SaldoInsuficienteError):
            servicio.transferir(origen, destino, 5000.0)

        # El circuito completo debe quedar consistente: nada se modifica.
        assert origen.saldo == saldo_origen_previo
        assert destino.saldo == saldo_destino_previo
        assert servicio.log_transferencias == []

    def test_transferencia_hacia_cuenta_inactiva_revierte_el_retiro(self, cuentas):
        origen, destino = cuentas
        destino.inactivar()
        servicio = ServicioTransferencias()
        saldo_origen_previo = origen.saldo

        with pytest.raises(Exception):
            servicio.transferir(origen, destino, 200.0)

        # La compensación debe dejar el saldo de origen como estaba.
        assert origen.saldo == saldo_origen_previo
