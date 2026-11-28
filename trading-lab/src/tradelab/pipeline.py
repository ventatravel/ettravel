"""Orquestador: Investigar > Probar > Analizar > Ejecutar(paper) > Mejorar."""
import json
from datetime import datetime
from pathlib import Path

from . import analyze as an, backtest as bt, data, execute, lean_bridge, research, risk
from .config import ROOT, load_config


def run(config_path=None, with_ahf=False) -> dict:
    cfg = load_config(config_path)
    run_dir = ROOT / "reports" / datetime.now().strftime("%Y%m%d_%H%M%S")
    run_dir.mkdir(parents=True, exist_ok=True)
    sym = cfg["symbols"][0]

    # 1-2. INVESTIGAR
    ahf = research.run_ai_hedge_fund(cfg["symbols"]) if with_ahf else None
    (run_dir / "hypothesis.md").write_text(research.hypothesis_note(cfg, ahf))
    price = data.get_prices(sym, cfg["start"], cfg["end"], cfg["interval"], cfg["provider"])

    # 3. PROBAR
    grid = bt.run_grid(price, cfg)
    grid.to_csv(run_dir / "grid_results.csv", index=False)
    best = grid.iloc[0]

    # 4. ANALIZAR
    rets = bt.best_returns(price, best, cfg)
    metrics = an.analyze(rets, run_dir)
    gates = risk.evaluate_gates(best, metrics, cfg)

    # 5. EJECUTAR (paper) solo si pasa las compuertas
    action = None
    if gates["passed"]:
        project = lean_bridge.export_lean(sym, int(best.fast), int(best.slow), run_dir / "lean_project")
        action = {"paper": execute.paper_signal(price, best.fast, best.slow, sym, run_dir),
                  "lean": lean_bridge.lean_commands(project)}

    # 6. MEJORAR: bitácora acumulativa de aprendizajes
    result = {"symbol": sym, "best": {"fast": int(best.fast), "slow": int(best.slow)},
              "sharpe_train": float(best.sharpe_train), "sharpe_oos": float(best.sharpe_oos),
              "metrics": metrics, "gates": gates, "action": action, "run_dir": str(run_dir),
              "synthetic_data": cfg["provider"] == "synthetic"}
    (run_dir / "result.json").write_text(json.dumps(result, indent=2, default=str))
    journal = ROOT / "reports" / "journal.md"
    with open(journal, "a") as fh:
        fh.write(f"- {run_dir.name} {sym} MA({result['best']['fast']},{result['best']['slow']}) "
                 f"OOS Sharpe {best.sharpe_oos:.2f} -> {'APROBADA' if gates['passed'] else 'RECHAZADA: ' + '; '.join(gates['reasons'])}\n")
    return result
