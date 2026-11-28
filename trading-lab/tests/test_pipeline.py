import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pytest
from tradelab import data, execute, pipeline, risk
from tradelab.config import load_config


def test_synthetic_pipeline(tmp_path, monkeypatch):
    cfg = load_config()
    cfg["provider"] = "synthetic"
    import yaml
    p = tmp_path / "c.yaml"; p.write_text(yaml.safe_dump(cfg))
    res = pipeline.run(str(p))
    assert (Path(res["run_dir"]) / "grid_results.csv").exists()
    assert "passed" in res["gates"]


def test_live_blocked_by_default(monkeypatch):
    monkeypatch.delenv("LIVE_TRADING_ENABLED", raising=False)
    with pytest.raises(PermissionError):
        execute.assert_live_ok(gates_passed=True, confirm=True)
