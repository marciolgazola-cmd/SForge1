#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="${ROOT_DIR}/venv"
PYTHON_BIN="${VENV_DIR}/bin/python"
STREAMLIT_BIN="${VENV_DIR}/bin/streamlit"

if [[ ! -x "${PYTHON_BIN}" ]]; then
  echo "[CognitoLink] Criando ambiente virtual em ${VENV_DIR}..."
  python3 -m venv "${VENV_DIR}"
fi

echo "[CognitoLink] Validando dependencias..."
if ! "${PYTHON_BIN}" - <<'PY'
import importlib.util
mods = ["streamlit", "pydantic", "pandas", "plotly", "requests", "ollama"]
missing = [m for m in mods if importlib.util.find_spec(m) is None]
raise SystemExit(1 if missing else 0)
PY
then
  echo "[CognitoLink] Instalando dependencias de requirements.txt..."
  "${PYTHON_BIN}" -m pip install --upgrade pip
  "${PYTHON_BIN}" -m pip install -r "${ROOT_DIR}/requirements.txt"
fi

echo "[CognitoLink] Iniciando Streamlit..."
exec "${STREAMLIT_BIN}" run "${ROOT_DIR}/cognitolink.py" "$@"
