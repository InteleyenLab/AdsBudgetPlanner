# AdsBudgetPlanner

Motor Python para estimar escenarios de pauta digital antes de invertir.

## Problema

El equipo necesita comparar presupuesto, CPC, tasa de lead y valor esperado sin depender de una hoja de cálculo frágil.

## Implementación

- `src/ads_budget_planner/calculator.py`: modelo inmutable de campaña.
- `src/ads_budget_planner/cli.py`: interfaz de línea de comandos.
- `tests/test_calculator.py`: casos de cálculo y división segura.
- `index.html`: demo visual rápida del mismo concepto.

## Uso

```bash
pip install -e .
ads-budget --budget 1500000 --cpc 2500 --lead-rate 0.04 --lead-value 18000
pytest
```

## Stack

Python 3.11+, dataclasses, argparse y pytest.

> Es un modelo de planeación. Debe contrastarse con datos reales de Ads Manager, CRM y atribución.