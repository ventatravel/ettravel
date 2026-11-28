"""Ejecución. Por diseño SOLO paper trading local o handoff a LEAN.

No hay código de broker aquí. El modo real exige: gates aprobados +
LIVE_TRADING_ENABLED=true + flag explícito + configurar el broker en LEAN.
"""
import json
from datetime import datetime, timezone
from pathlib import Path

from .risk import live_allowed


def paper_signal(price, fast, slow, symbol, out_dir: Path) -> dict:
    f, s = price.rolling(int(fast)).mean(), price.rolling(int(slow)).mean()
    side = "LONG" if f.iloc[-1] > s.iloc[-1] else "FLAT"
    rec = {"ts": datetime.now(timezone.utc).isoformat(), "symbol": symbol,
           "side": side, "last_price": float(price.iloc[-1]), "mode": "paper"}
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "paper_ledger.jsonl", "a") as fh:
        fh.write(json.dumps(rec) + "\n")
    return rec


def assert_live_ok(gates_passed: bool, confirm: bool):
    if not (gates_passed and confirm and live_allowed()):
        raise PermissionError(
            "Ejecución real bloqueada: requiere gates aprobados, "
            "--i-understand-the-risk y LIVE_TRADING_ENABLED=true.")
