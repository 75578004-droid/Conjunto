# KataTDD - Cálculo de Promedio

## Propósito
Adquirir la mecánica para realizar TDD (Test-Driven Development)

## Problema
Hallar el promedio de un conjunto de números

## Estructura del Proyecto
```
KataTDD/
├── .gitignore
├── README.md
├── main.py
├── src/
│   └── logica/
│       ├── __init__.py
│       └── Conjunto.py
└── tests/
    ├── __init__.py
    └── TestConjunto.py
```

## Escenarios de Prueba
1. Cuando no se tiene elementos, promedio() debe devolver None
2. Cuando se tiene un solo elemento, promedio() debe ser el mismo elemento
3. Cuando se tiene dos elementos, promedio() debe ser la suma dividido 2
4. Cuando se tiene n elementos, promedio() es la suma dividido n

## Ejecutar las Pruebas
```bash
python -m unittest -v tests/TestConjunto.py
```

## Ejecutar la Aplicación
```bash
python main.py
```
