"""[5] QuantConnect LEAN: genera el proyecto del motor desde la estrategia ganadora."""
from pathlib import Path
from .config import ROOT


def export_lean(symbol: str, fast: int, slow: int, dest: Path | None = None) -> Path:
    tpl = (ROOT / "lean" / "MaCross" / "main.py").read_text()
    code = (tpl.replace("__SYMBOL__", symbol)
               .replace("__FAST__", str(fast)).replace("__SLOW__", str(slow)))
    dest = dest or ROOT / "reports" / "lean_project"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "main.py").write_text(code)
    return dest


def lean_commands(project: Path) -> list[str]:
    return [
        "pip install lean && lean init            # requiere Docker + cuenta QuantConnect",
        f"lean backtest {project}",
        f"lean live {project} --brokerage Paper    # paper trading en LEAN",
    ]
