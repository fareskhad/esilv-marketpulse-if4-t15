#!/usr/bin/env bash
# verifie le projet comme la CI : style, formatage, puis tests avec couverture
set -euo pipefail

ruff check .
ruff format --check .
pytest -q --cov
