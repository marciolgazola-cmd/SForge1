#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WEB_DIR="${ROOT_DIR}/web"
HOST="${HOST:-0.0.0.0}"
PORT="${PORT:-8080}"

if [[ ! -d "${WEB_DIR}/node_modules" ]]; then
  echo "[Web UI] Instalando dependencias..."
  npm --prefix "${WEB_DIR}" ci
fi

echo "[Web UI] Iniciando em http://localhost:${PORT}"
exec npm --prefix "${WEB_DIR}" run dev -- --hostname "${HOST}" --port "${PORT}"
