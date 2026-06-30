"""Excepciones propias del dominio bancario."""


class SaldoInsuficienteError(Exception):
    """Se lanza cuando una cuenta no tiene saldo suficiente para una operación."""
    pass


class MontoInvalidoError(Exception):
    """Se lanza cuando se intenta operar con un monto menor o igual a cero."""
    pass


class CuentaInactivaError(Exception):
    """Se lanza cuando se intenta operar sobre una cuenta inactiva."""
    pass
