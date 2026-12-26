#!/usr/bin/env bash
# lance le dashboard ; avec --sample, il utilise l'echantillon hors ligne de data/sample
set -euo pipefail

if [ "${1:-}" = "--sample" ]; then
  export MARKETPULSE_SOURCE=sample
  echo "Mode hors ligne : donnees d'exemple de data/sample, pas des donnees LIVE"
fi

python src/app/dashboard.py
