#!/usr/bin/env bash
# Clona los repos grandes (opcionales) en vendor/. Requiere acceso a github.com.
set -euo pipefail
cd "$(dirname "$0")/../vendor"
[ -d ai-hedge-fund ] || git clone --depth 1 https://github.com/virattt/ai-hedge-fund.git
[ -d Lean ]          || git clone --depth 1 https://github.com/QuantConnect/Lean.git
echo "Listo. OpenBB:   pip install openbb"
echo "       LEAN CLI: pip install lean && lean init   (requiere Docker)"
echo "       AI Hedge Fund: cd vendor/ai-hedge-fund && poetry install && cp .env.example .env"
