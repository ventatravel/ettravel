import argparse
import json

from . import pipeline


def main():
    ap = argparse.ArgumentParser(prog="tradelab")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="Ejecuta el ciclo completo (hasta paper trading)")
    r.add_argument("--config")
    r.add_argument("--ahf", action="store_true", help="Incluye AI Hedge Fund")
    a = ap.parse_args()
    res = pipeline.run(a.config, with_ahf=a.ahf)
    print(json.dumps(res, indent=2, default=str))
    if res["synthetic_data"]:
        print("\nAVISO: datos sintéticos, solo prueba técnica del pipeline.")


if __name__ == "__main__":
    main()
