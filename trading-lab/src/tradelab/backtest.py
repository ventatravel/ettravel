"""[3] VectorBT: backtest vectorizado de cientos de variaciones.

Divide en entrenamiento (elige parámetros) y OOS (valida). Elegir el mejor
sobre todos los datos es la receta del sobreajuste, por eso no se hace.
"""
import numpy as np
import pandas as pd
import vectorbt as vbt


def _portfolio(price, fast, slow, fees, slippage, freq):
    f = vbt.MA.run(price, fast, short_name="f")
    s = vbt.MA.run(price, slow, short_name="s")
    return vbt.Portfolio.from_signals(
        price, f.ma_crossed_above(s), f.ma_crossed_below(s),
        fees=fees, slippage=slippage, freq=freq, init_cash=10_000,
    )


def _annualization_freq(interval):
    return {"1d": "1D", "1h": "1h", "15m": "15min", "5m": "5min"}.get(interval, "1D")


def run_grid(price: pd.Series, cfg: dict) -> pd.DataFrame:
    g, costs = cfg["grid"], cfg["costs"]
    freq = _annualization_freq(cfg.get("interval", "1d"))
    cut = int(len(price) * cfg["split"]["train_fraction"])
    train, test = price.iloc[:cut], price.iloc[cut:]

    fast = np.array([f for f in g["fast"]])
    slow = np.array([s for s in g["slow"]])
    combos = [(f, s) for f in fast for s in slow if f < s]
    fa, sl = zip(*combos)

    # MA.run con listas pareadas (param_product=False) -> una columna por combinación
    def run(p):
        f = vbt.MA.run(p, list(fa), short_name="f")
        s = vbt.MA.run(p, list(sl), short_name="s")
        return vbt.Portfolio.from_signals(
            p, f.ma_crossed_above(s), f.ma_crossed_below(s),
            fees=costs["fees"], slippage=costs["slippage"], freq=freq, init_cash=10_000)

    pf_tr, pf_te = run(train), run(test)
    df = pd.DataFrame({
        "fast": fa, "slow": sl,
        "sharpe_train": pf_tr.sharpe_ratio().values,
        "sharpe_oos": pf_te.sharpe_ratio().values,
        "return_oos": pf_te.total_return().values,
        "maxdd_oos": pf_te.max_drawdown().abs().values,
        "trades_oos": pf_te.trades.count().values,
    })
    return df.sort_values("sharpe_train", ascending=False).reset_index(drop=True)


def best_returns(price: pd.Series, row: pd.Series, cfg: dict) -> pd.Series:
    """Retornos diarios OOS de la combinación elegida (entrada para QuantStats)."""
    cut = int(len(price) * cfg["split"]["train_fraction"])
    pf = _portfolio(price.iloc[cut:], int(row.fast), int(row.slow),
                    cfg["costs"]["fees"], cfg["costs"]["slippage"],
                    _annualization_freq(cfg.get("interval", "1d")))
    return pf.returns()
