"""Compuertas de riesgo: la IA no opera a ciegas, los datos deciden."""
import os


def evaluate_gates(row, oos_metrics: dict, cfg: dict) -> dict:
    g = cfg["risk_gates"]
    reasons = []
    if row.sharpe_oos < g["min_oos_sharpe"]:
        reasons.append(f"Sharpe OOS {row.sharpe_oos:.2f} < {g['min_oos_sharpe']}")
    if abs(oos_metrics["max_drawdown"]) > g["max_drawdown"]:
        reasons.append(f"Drawdown {abs(oos_metrics['max_drawdown']):.1%} > {g['max_drawdown']:.0%}")
    if row.trades_oos < g["min_trades"]:
        reasons.append(f"Solo {int(row.trades_oos)} operaciones OOS (< {g['min_trades']})")
    if row.sharpe_train > 0 and row.sharpe_oos < g["max_sharpe_decay"] * row.sharpe_train:
        reasons.append("Sharpe OOS se degrada demasiado vs. entrenamiento (posible sobreajuste)")
    return {"passed": not reasons, "reasons": reasons}


def live_allowed() -> bool:
    return os.getenv("LIVE_TRADING_ENABLED", "false").lower() == "true"
