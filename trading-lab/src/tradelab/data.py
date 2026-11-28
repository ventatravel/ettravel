"""[1] OpenBB: capa de datos de mercado.

Orden en provider=auto: OpenBB -> yfinance. `synthetic` genera datos falsos
y SOLO sirve para probar el pipeline (nunca para sacar conclusiones).
"""
import numpy as np
import pandas as pd


def _openbb(symbol, start, end, interval):
    from openbb import obb  # pip install openbb
    df = obb.equity.price.historical(
        symbol, start_date=start, end_date=end, interval=interval, provider="yfinance"
    ).to_df()
    return df["close"]


def _yfinance(symbol, start, end, interval):
    import yfinance as yf
    df = yf.download(symbol, start=start, end=end, interval=interval,
                     auto_adjust=True, progress=False)
    if df.empty:
        raise RuntimeError(f"yfinance no devolvió datos para {symbol}")
    close = df["Close"]
    return close.iloc[:, 0] if isinstance(close, pd.DataFrame) else close


def synthetic(start, end, seed=7):
    idx = pd.bdate_range(start, end)
    rng = np.random.default_rng(seed)
    # tendencia por regímenes para que haya algo que encontrar
    drift = np.repeat(rng.normal(0.0003, 0.0006, len(idx) // 250 + 1), 250)[: len(idx)]
    ret = drift + rng.normal(0, 0.01, len(idx))
    return pd.Series(100 * np.exp(np.cumsum(ret)), index=idx, name="close")


def get_prices(symbol, start, end, interval="1d", provider="auto") -> pd.Series:
    if provider == "synthetic":
        return synthetic(start, end)
    order = {"auto": [_openbb, _yfinance], "openbb": [_openbb], "yfinance": [_yfinance]}[provider]
    errors = []
    for fn in order:
        try:
            s = fn(symbol, start, end, interval).dropna()
            s.name = symbol
            return s
        except Exception as e:  # noqa: BLE001
            errors.append(f"{fn.__name__}: {e}")
    raise RuntimeError("No se pudieron obtener datos -> " + " | ".join(errors))
