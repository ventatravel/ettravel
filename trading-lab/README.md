# tradelab: sistema de investigación de trading con Claude Code

Implementa el diagrama del carrusel: Claude Code orquesta cinco repos de código abierto en el ciclo
**Investigar → Probar → Analizar → Ejecutar → Mejorar**.

```
Hipótesis ─► Claude Code (orquestador) ─► Sistema validado
               │  OpenBB          datos             src/tradelab/data.py
               │  AI Hedge Fund   investigación     src/tradelab/research.py   (vendor/, opcional)
               │  VectorBT        backtesting       src/tradelab/backtest.py
               │  QuantStats      análisis          src/tradelab/analyze.py
               └  QuantConnect LEAN  motor/ejecución src/tradelab/lean_bridge.py + lean/
```

## Uso
```bash
make setup && make test
# edita config/strategy.yaml (activo, fechas, grilla, umbrales de riesgo)
make run            # ciclo completo hasta paper trading
make vendor         # opcional: AI Hedge Fund + LEAN
```
Salida en `reports/<fecha>/`: `grid_results.csv`, `quantstats_report.html`, `result.json`, proyecto LEAN si la estrategia aprueba; bitácora acumulada en `reports/journal.md`.

En Claude Code, abre esta carpeta y usa `/full-cycle SPY`, `/research`, `/backtest`, `/analyze`, `/paper`, `/improve`; hay cinco subagentes en `.claude/agents/`.

## Seguridad (el objetivo es investigar, no operar a ciegas)
- Backtest con costos y validación **fuera de muestra**; el mejor en entrenamiento no es el elegido por sus resultados totales.
- **Compuertas de riesgo** (`config/strategy.yaml`): Sharpe OOS mínimo, drawdown máximo, nº de operaciones y degradación OOS/entrenamiento.
- Ejecución: solo paper local o proyecto LEAN. No hay código de broker (MetaTrader 5, Robinhood, Zerodha, etc. se configuran en LEAN por ti). La función `execute.assert_live_ok` bloquea el modo real salvo `LIVE_TRADING_ENABLED=true` + confirmación explícita + gates aprobados; hoy no hay ruta de ejecución real conectada.
- Esto no es asesoría financiera. Un backtest bueno no garantiza resultados futuros.

## Estado de la verificación
- Probado: pipeline completo y tests con datos **sintéticos** (Python 3.13, vectorbt 1.2, quantstats 0.0.86).
- No probado en este entorno (red bloqueada): descarga real con OpenBB/yfinance, AI Hedge Fund, LEAN/Docker.
- Plantilla LEAN (`lean/MaCross/main.py`) sin ejecutar.
