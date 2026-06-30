# language: es
Característica: Transferencia entre cuentas bancarias
  Como cliente del banco
  Quiero transferir dinero de mi cuenta a otra cuenta
  Para poder pagarle a otra persona sin usar efectivo

  Escenario: Transferencia exitosa entre dos cuentas activas
    Dado que la cuenta "C-001" tiene un saldo de 1000.0
    Y que la cuenta "C-002" tiene un saldo de 500.0
    Cuando transfiero 300.0 de la cuenta "C-001" a la cuenta "C-002"
    Entonces el saldo de la cuenta "C-001" debe ser 700.0
    Y el saldo de la cuenta "C-002" debe ser 800.0

  Escenario: Transferencia rechazada por fondos insuficientes
    Dado que la cuenta "C-001" tiene un saldo de 100.0
    Y que la cuenta "C-002" tiene un saldo de 500.0
    Cuando transfiero 300.0 de la cuenta "C-001" a la cuenta "C-002"
    Entonces la operación debe fallar con el error "SaldoInsuficienteError"
    Y el saldo de la cuenta "C-001" debe ser 100.0
    Y el saldo de la cuenta "C-002" debe ser 500.0

  Escenario: Transferencia rechazada por monto inválido
    Dado que la cuenta "C-001" tiene un saldo de 1000.0
    Y que la cuenta "C-002" tiene un saldo de 500.0
    Cuando transfiero -50.0 de la cuenta "C-001" a la cuenta "C-002"
    Entonces la operación debe fallar con el error "MontoInvalidoError"
