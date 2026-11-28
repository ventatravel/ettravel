"""[2] AI Hedge Fund: investigación multiagente (opcional, vendor/ai-hedge-fund)."""
import shutil
import subprocess
from pathlib import Path

from .config import ROOT

VENDOR = ROOT / "vendor" / "ai-hedge-fund"


def run_ai_hedge_fund(tickers: list[str]) -> str:
    """Lanza el análisis multiagente. Solo produce opiniones; no ejecuta órdenes."""
    if not VENDOR.exists():
        return "(ai-hedge-fund no instalado: ejecuta scripts/setup_vendor.sh)"
    poetry = shutil.which("poetry")
    if not poetry:
        return "(instala poetry para usar ai-hedge-fund)"
    cmd = [poetry, "run", "python", "src/main.py", "--ticker", ",".join(tickers)]
    out = subprocess.run(cmd, cwd=VENDOR, capture_output=True, text=True, timeout=900)
    return out.stdout or out.stderr


def hypothesis_note(cfg: dict, ahf_output: str | None = None) -> str:
    note = f"# Hipótesis\n\n{cfg['hypothesis']}\n\nSímbolos: {', '.join(cfg['symbols'])}\n"
    if ahf_output:
        note += f"\n## Opinión de AI Hedge Fund\n\n```\n{ahf_output.strip()}\n```\n"
    return note
