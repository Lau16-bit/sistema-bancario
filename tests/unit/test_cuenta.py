"""Pruebas unitarias del método Cuenta.retirar (y casos relacionados de depositar)."""
import pytest
from src.banca.modelos import Cuenta, Cliente
from src.banca.excepciones import SaldoInsuficienteError, MontoInvalidoError, CuentaInactivaError


@pytest.fixture
def cuenta():
    cliente = Cliente(dni="12345678", nombre="Lautaro")
    return Cuenta(numero="C-001", titular=cliente, saldo=1000.0)


class TestRetirar:
    """Suite de pruebas unitarias para el método Cuenta.retirar."""

    def test_retiro_exitoso_descuenta_saldo(self, cuenta):
        cuenta.retirar(300.0)
        assert cuenta.saldo == 700.0

    def test_retiro_exitoso_registra_historial(self, cuenta):
        cuenta.retirar(300.0)
        assert ("retiro", 300.0) in cuenta.historial

    def test_retiro_monto_negativo_lanza_excepcion(self, cuenta):
        with pytest.raises(MontoInvalidoError):
            cuenta.retirar(-50.0)

    def test_retiro_monto_cero_lanza_excepcion(self, cuenta):
        with pytest.raises(MontoInvalidoError):
            cuenta.retirar(0.0)

    def test_retiro_mayor_a_saldo_lanza_excepcion(self, cuenta):
        with pytest.raises(SaldoInsuficienteError):
            cuenta.retirar(5000.0)

    def test_retiro_en_cuenta_inactiva_lanza_excepcion(self, cuenta):
        cuenta.inactivar()
        with pytest.raises(CuentaInactivaError):
            cuenta.retirar(100.0)

    def test_retiro_no_modifica_saldo_si_falla(self, cuenta):
        saldo_previo = cuenta.saldo
        with pytest.raises(SaldoInsuficienteError):
            cuenta.retirar(99999.0)
        assert cuenta.saldo == saldo_previo
