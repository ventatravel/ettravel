from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]


def load_config(path=None) -> dict:
    p = Path(path) if path else ROOT / "config" / "strategy.yaml"
    with open(p) as fh:
        return yaml.safe_load(fh)
