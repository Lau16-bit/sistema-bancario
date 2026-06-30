from behave import given, when, then
from src.banca.modelos import Cuenta, Cliente
from src.banca.servicios import ServicioTransferencias
from src.banca import excepciones


@given('que la cuenta "{numero}" tiene un saldo de {saldo:g}')
def step_crear_cuenta(context, numero, saldo):
    if not hasattr(context, "cuentas"):
        context.cuentas = {}
    cliente = Cliente(dni="00000000", nombre=f"Titular {numero}")
    context.cuentas[numero] = Cuenta(numero=numero, titular=cliente, saldo=saldo)


@when('transfiero {monto:g} de la cuenta "{origen}" a la cuenta "{destino}"')
def step_transferir(context, monto, origen, destino):
    context.servicio = ServicioTransferencias()
    context.error = None
    try:
        context.servicio.transferir(context.cuentas[origen], context.cuentas[destino], monto)
    except Exception as e:
        context.error = e


@then('el saldo de la cuenta "{numero}" debe ser {saldo_esperado:g}')
def step_verificar_saldo(context, numero, saldo_esperado):
    assert context.cuentas[numero].saldo == saldo_esperado, (
        f"Saldo de {numero} esperado {saldo_esperado}, obtenido {context.cuentas[numero].saldo}"
    )


@then('la operación debe fallar con el error "{nombre_excepcion}"')
def step_verificar_error(context, nombre_excepcion):
    assert context.error is not None, "Se esperaba una excepción y no se produjo ninguna."
    clase_excepcion = getattr(excepciones, nombre_excepcion)
    assert isinstance(context.error, clase_excepcion), (
        f"Se esperaba {nombre_excepcion}, se obtuvo {type(context.error).__name__}"
    )
