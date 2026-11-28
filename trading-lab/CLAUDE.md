# tradelab: Claude Code como orquestador de investigación de trading

Ciclo: **Investigar → Probar → Analizar → Ejecutar (paper) → Mejorar**.

| Etapa | Herramienta | Código | Subagente |
|---|---|---|---|
| Datos | OpenBB | `src/tradelab/data.py` | `data-engineer` |
| Investigación | AI Hedge Fund | `src/tradelab/research.py` | `researcher` |
| Backtesting | VectorBT | `src/tradelab/backtest.py` | `backtester` |
| Análisis | QuantStats | `src/tradelab/analyze.py` | `analyst` |
| Motor/ejecución | QuantConnect LEAN | `src/tradelab/lean_bridge.py`, `lean/` | `executor` |

## Reglas innegociables
1. Nunca ejecutes órdenes reales. Solo paper trading o generar el proyecto LEAN. El modo real requiere que el usuario lo active él mismo (`LIVE_TRADING_ENABLED=true`, confirmación explícita, gates aprobados; ver `execute.assert_live_ok`).
2. Nunca pidas, escribas ni imprimas claves de broker. Van en `.env` (ignorado por git).
3. Elige parámetros con datos de entrenamiento y valida en OOS. Jamás reportes solo el mejor resultado "en muestra".
4. Si `provider: synthetic`, di claramente que los resultados no significan nada.
5. Si una estrategia falla las compuertas de `config/strategy.yaml`, repórtalo y propón una hipótesis nueva; no relajes los umbrales para que pase.
6. Registra cada ejecución en `reports/journal.md` (lo hace `pipeline.run`).

## Comandos
- `make setup` / `make test` / `make run` / `make run-ahf`
- Slash commands: `/research`, `/backtest`, `/analyze`, `/paper`, `/improve`, `/full-cycle`
