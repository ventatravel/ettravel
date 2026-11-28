"""[4] QuantStats: métricas de rendimiento y riesgo + informe HTML."""
from pathlib import Path
import quantstats as qs


def analyze(returns, out_dir: Path, title="Estrategia (OOS)") -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    returns = returns.astype(float)
    if getattr(returns.index, "tz", None) is not None:
        returns.index = returns.index.tz_localize(None)
    metrics = {
        "cagr": float(qs.stats.cagr(returns)),
        "sharpe": float(qs.stats.sharpe(returns)),
        "sortino": float(qs.stats.sortino(returns)),
        "volatility": float(qs.stats.volatility(returns)),
        "max_drawdown": float(qs.stats.max_drawdown(returns)),
        "win_rate": float(qs.stats.win_rate(returns)),
    }
    try:
        qs.reports.html(returns, benchmark=None, title=title,
                        output=str(out_dir / "quantstats_report.html"))
    except Exception as e:  # el informe es un extra; las métricas mandan
        metrics["report_error"] = str(e)
    return metrics
