#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd -- "$ROOT"
if [[ ! -x .venv/bin/python ]]; then bash install.sh; fi
if [[ -t 1 && "${NO_COLOR:-}" == "" ]]; then
  printf '\033[1;32m'
  trap 'printf "\033[0m"' EXIT
fi
.venv/bin/python pixelcipher.py "$@"
