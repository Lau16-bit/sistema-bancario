"""Modelos del dominio: Cliente y Cuenta."""
from dataclasses import dataclass, field
from .excepciones import SaldoInsuficienteError, MontoInvalidoError, CuentaInactivaError


@dataclass
class Cliente:
    dni: str
    nombre: str


@dataclass
class Cuenta:
    numero: str
    titular: Cliente
    saldo: float = 0.0
    activa: bool = True
    historial: list = field(default_factory=list)

    def depositar(self, monto: float) -> None:
        if monto <= 0:
            raise MontoInvalidoError("El monto a depositar debe ser mayor a cero.")
        if not self.activa:
            raise CuentaInactivaError(f"La cuenta {self.numero} está inactiva.")
        self.saldo += monto
        self.historial.append(("deposito", monto))

    def retirar(self, monto: float) -> None:
        if monto <= 0:
            raise MontoInvalidoError("El monto a retirar debe ser mayor a cero.")
        if not self.activa:
            raise CuentaInactivaError(f"La cuenta {self.numero} está inactiva.")
        if monto > self.saldo:
            raise SaldoInsuficienteError(
                f"Saldo insuficiente en cuenta {self.numero}: disponible {self.saldo}, solicitado {monto}."
            )
        self.saldo -= monto
        self.historial.append(("retiro", monto))

    def inactivar(self) -> None:
        self.activa = False
