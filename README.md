# Sistema Bancario Simplificado

Proyecto pequeño en Python que modela operaciones básicas de un banco
(cuentas, depósitos, retiros y transferencias entre cuentas). Fue creado
como base para el **TP7 - Gestión de la calidad del software** de
Ingeniería de Software III (FCEQyN - UNaM).

## Estructura

```
sistema-bancario/
├── src/banca/
│   ├── modelos.py        # Cliente, Cuenta (depositar, retirar, inactivar)
│   ├── servicios.py       # ServicioTransferencias (circuito entre cuentas)
│   └── excepciones.py     # Excepciones del dominio
├── tests/
│   ├── unit/               # Pruebas unitarias (pytest)
│   └── integration/        # Pruebas de integración (pytest)
├── features/
│   ├── transferencia.feature   # Escenarios Gherkin
│   └── steps/                  # Step definitions (behave)
├── requirements.txt
└── pytest.ini
```

## Instalación local

```bash
python3 -m venv venv
source venv/bin/activate        # En Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecutar pruebas unitarias e integración (pytest)

```bash
python -m pytest -v
```

## Ejecutar escenarios Gherkin (behave)

```bash
python -m behave
```

## Librerías de testing utilizadas

- **pytest**: framework de pruebas unitarias y de integración para Python.
- **behave**: implementación de Gherkin/BDD para Python (equivalente a Cucumber).
