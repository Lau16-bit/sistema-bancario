"""Servicios de negocio: operaciones que involucran más de una cuenta."""
from .modelos import Cuenta
from .excepciones import MontoInvalidoError


class ServicioTransferencias:
    """Orquesta transferencias entre cuentas, dejando registro de cada operación."""

    def __init__(self):
        self.log_transferencias = []

    def transferir(self, origen: Cuenta, destino: Cuenta, monto: float) -> None:
        if monto <= 0:
            raise MontoInvalidoError("El monto a transferir debe ser mayor a cero.")

        # Circuito operativo: retiro en origen -> depósito en destino -> registro.
        origen.retirar(monto)
        try:
            destino.depositar(monto)
        except Exception:
            # Compensación: si falla el depósito, se revierte el retiro.
            origen.depositar(monto)
            raise

        self.log_transferencias.append(
            {"origen": origen.numero, "destino": destino.numero, "monto": monto}
        )
