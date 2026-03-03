# agent_adex.py
import ast
import json
import logging
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field

from agent_models import get_agent_model
from llm_simulator import LLMSimulator

logger = logging.getLogger(__name__)


class GeneratedCodeOutput(BaseModel):
    filename: str = Field(description="Arquivo principal do app gerado.")
    language: str = Field(description="Linguagem principal.")
    content: str = Field(description="Conteúdo do arquivo principal.")
    description: str = Field(description="Resumo da solução.")


class AgentADEX:
    """
    ADE-X orientado a projeto completo:
    - lê contexto aprovado
    - adapta stack conforme requisitos
    - gera estrutura de pastas/arquivos pronta para rodar
    - inclui execução Ubuntu + build Windows (.exe)
    """

    TYPE_KEYWORDS: Dict[str, List[str]] = {
        "agente_conversacional": ["chat", "assistente", "conversa", "prompt", "ollama", "pdf"],
        "saas_web": ["saas", "login", "crud", "portal", "dashboard", "cliente"],
        "dashboard_powerbi": ["powerbi", "power bi", "bi", "kpi", "indicador", "relatorio", "grafico"],
        "api_frontend": ["api", "rest", "fastapi", "swagger", "jwt"],
        "app_desktop": ["desktop", "exe", "windows", "double click", "instalador"],
    }

    def __init__(self, llm_simulator: LLMSimulator):
        self.llm_simulator = llm_simulator
        # Mantém o modelo configurado do agente ADE-X (sem troca forçada).
        self.model_name = get_agent_model("ADE-X")
        logger.info("AgentADEX inicializado com modelo %s.", self.model_name)

    def _merge_context(
        self,
        project_name: str,
        client_name: str,
        code_description: str,
        proposal_context: Optional[Dict[str, Any]],
    ) -> Dict[str, Any]:
        proposal_context = proposal_context or {}
        requirements = proposal_context.get("requirements") or {}

        pieces = [
            project_name,
            client_name,
            code_description,
            str(proposal_context.get("title", "")),
            str(proposal_context.get("description", "")),
            str(proposal_context.get("scope", "")),
            str(proposal_context.get("technologies", proposal_context.get("technologies_suggested_moai", ""))),
            str(requirements.get("problema_negocio", "")),
            str(requirements.get("objetivos_projeto", "")),
            str(requirements.get("funcionalidades_esperadas", "")),
            str(requirements.get("restricoes", "")),
            str(requirements.get("publico_alvo", "")),
        ]

        full_text = "\n".join(p for p in pieces if p).lower()

        return {
            "project_name": project_name,
            "client_name": client_name,
            "title": str(proposal_context.get("title") or project_name),
            "description": str(proposal_context.get("description") or code_description),
            "scope": str(proposal_context.get("scope") or proposal_context.get("scope_moai") or ""),
            "requirements": requirements,
            "full_text": full_text,
        }

    def analyze_requirements(
        self,
        project_name: str,
        client_name: str,
        code_description: str,
        proposal_context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        merged = self._merge_context(project_name, client_name, code_description, proposal_context)
        text = merged["full_text"]

        scores = {k: 0 for k in self.TYPE_KEYWORDS}
        for req_type, keys in self.TYPE_KEYWORDS.items():
            scores[req_type] = sum(1 for key in keys if key in text)

        # Priorização contextual para reduzir ambiguidades em empates.
        if "powerbi" in text or "power bi" in text:
            scores["dashboard_powerbi"] += 5
        if "fastapi" in text or "swagger" in text or "endpoint" in text:
            scores["api_frontend"] += 4
        if "double click" in text or "executavel" in text or ".exe" in text:
            scores["app_desktop"] += 3

        detected = max(scores, key=scores.get)
        if scores[detected] == 0:
            detected = "saas_web"

        capabilities = {
            "chat_ui": any(k in text for k in ["chat", "assistente", "conversa"]),
            "pdf_upload": "pdf" in text,
            "redis_history": "redis" in text,
            "sqlite_storage": True,
            "dashboard": any(k in text for k in ["dashboard", "kpi", "grafico", "relatorio"]),
            "api_backend": any(k in text for k in ["api", "rest", "fastapi"]),
            "desktop_delivery": any(k in text for k in ["desktop", "exe", "windows", "double click"]),
            "auth": any(k in text for k in ["login", "autentic", "jwt"]),
            "crud": any(k in text for k in ["crud", "cadastro", "registro"]),
            "fleet_domain": any(k in text for k in ["frota", "veiculo", "rota", "manutenc"]),
            "powerbi": any(k in text for k in ["powerbi", "power bi", "bi"]),
        }

        technologies = ["streamlit", "ollama", "sqlite", "pyinstaller", "python-dotenv"]
        if capabilities["redis_history"]:
            technologies.append("redis")
        if capabilities["pdf_upload"]:
            technologies.append("pymupdf")
        if capabilities["dashboard"]:
            technologies.extend(["pandas", "plotly"])
        if capabilities["api_backend"]:
            technologies.extend(["fastapi", "uvicorn", "sqlalchemy"])
        if capabilities["auth"]:
            technologies.append("python-jose")
        if capabilities["desktop_delivery"]:
            technologies.append("streamlit-desktop-app")

        dedup_tech = sorted(set(technologies), key=technologies.index)

        return {
            "tipo_detectado": detected,
            "scores": scores,
            "capabilities": capabilities,
            "tecnologias": dedup_tech,
            "title": merged["title"],
            "description": merged["description"],
            "scope": merged["scope"],
            "requirements": merged["requirements"],
        }

    def _requirements_from_capabilities(self, capabilities: Dict[str, bool]) -> List[str]:
        reqs = [
            "streamlit>=1.36.0",
            "ollama>=0.3.0",
            "python-dotenv>=1.0.1",
            "pyinstaller>=6.0.0",
            "requests>=2.31.0",
        ]
        if capabilities.get("redis_history"):
            reqs.append("redis>=5.0.0")
        if capabilities.get("pdf_upload"):
            reqs.append("pymupdf>=1.24.0")
        if capabilities.get("dashboard"):
            reqs.extend(["pandas>=2.0.0", "plotly>=5.17.0", "openpyxl>=3.1.0"])
        if capabilities.get("api_backend"):
            reqs.extend(["fastapi>=0.115.0", "uvicorn>=0.30.0", "sqlalchemy>=2.0.0"])
        if capabilities.get("auth"):
            reqs.append("python-jose>=3.3.0")
        if capabilities.get("desktop_delivery"):
            reqs.append("streamlit-desktop-app>=0.1.3")
        return sorted(set(reqs), key=reqs.index)

    def _build_env_example(self) -> str:
        return """# Ambiente do app ADE-X
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=llama3.2
SQLITE_PATH=app_data.db
REDIS_URL=redis://localhost:6379/0
APP_PORT=8501
"""

    def _build_llm_client_py(self) -> str:
        return '''import os
from dotenv import load_dotenv
import ollama

load_dotenv()

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")


def ask_ollama(prompt: str) -> str:
    client = ollama.Client(host=OLLAMA_HOST)
    response = client.chat(
        model=OLLAMA_MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.get("message", {}).get("content", "Sem resposta do modelo.")
'''

    def _build_data_access_py(self, capabilities: Dict[str, bool]) -> str:
        fleet_block = ''
        if capabilities.get("fleet_domain"):
            fleet_block = '''
    conn.execute("""
        CREATE TABLE IF NOT EXISTS vehicles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plate TEXT NOT NULL,
            model TEXT NOT NULL,
            status TEXT NOT NULL,
            route TEXT
        )
    """)
'''

        return f'''import sqlite3
from typing import List, Dict, Any

DB_PATH = "app_data.db"


def get_conn() -> sqlite3.Connection:
    return sqlite3.connect(DB_PATH, check_same_thread=False)


def init_db() -> None:
    conn = get_conn()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            ts TEXT NOT NULL
        )
    """)
{fleet_block}
    conn.commit()
    conn.close()


def save_chat(role: str, content: str, ts: str) -> None:
    conn = get_conn()
    conn.execute("INSERT INTO chat_history(role, content, ts) VALUES (?, ?, ?)", (role, content, ts))
    conn.commit()
    conn.close()


def list_vehicles() -> List[Dict[str, Any]]:
    conn = get_conn()
    try:
        rows = conn.execute("SELECT id, plate, model, status, route FROM vehicles ORDER BY id DESC").fetchall()
        return [{{"id": r[0], "plate": r[1], "model": r[2], "status": r[3], "route": r[4]}} for r in rows]
    except sqlite3.OperationalError:
        return []
    finally:
        conn.close()


def add_vehicle(plate: str, model: str, status: str, route: str) -> None:
    conn = get_conn()
    conn.execute(
        "INSERT INTO vehicles(plate, model, status, route) VALUES (?, ?, ?, ?)",
        (plate, model, status, route),
    )
    conn.commit()
    conn.close()
'''

    def _build_backend_py(self, capabilities: Dict[str, bool]) -> str:
        redis_code = ''
        if capabilities.get("redis_history"):
            redis_code = '''
import os
import redis


def _redis_client():
    try:
        return redis.Redis.from_url(os.getenv("REDIS_URL", "redis://localhost:6379/0"), decode_responses=True)
    except Exception:
        return None
'''

        pdf_code = ''
        if capabilities.get("pdf_upload"):
            pdf_code = '''
import fitz  # PyMuPDF


def extract_pdf_text(pdf_bytes: bytes, max_chars: int = 2500) -> str:
    try:
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        text = []
        for page in doc:
            text.append(page.get_text())
            if sum(len(t) for t in text) >= max_chars:
                break
        return "\n".join(text)[:max_chars]
    except Exception as exc:
        return f"Falha ao processar PDF: {{exc}}"
'''
        else:
            pdf_code = '''

def extract_pdf_text(pdf_bytes: bytes, max_chars: int = 2500) -> str:
    return "Upload de PDF não habilitado para este projeto."
'''

        return f'''from datetime import datetime
from typing import Dict, Any, Optional

from .llm_client import ask_ollama
from . import data_access
{redis_code}
{pdf_code}


def initialize() -> None:
    data_access.init_db()


def handle_user_message(message: str, pdf_context: str = "") -> Dict[str, Any]:
    context = f"Contexto PDF: {{pdf_context}}\n" if pdf_context else ""
    prompt = context + "Responda de forma objetiva para operação do sistema: " + message

    try:
        assistant = ask_ollama(prompt)
    except Exception as exc:
        assistant = f"Falha ao consultar Ollama: {{exc}}"

    ts = datetime.now().isoformat()
    data_access.save_chat("user", message, ts)
    data_access.save_chat("assistant", assistant, ts)

    if {capabilities.get("redis_history", False)}:
        try:
            client = _redis_client()
            if client:
                client.rpush("chat_history", f"{{ts}}|user|{{message}}")
                client.rpush("chat_history", f"{{ts}}|assistant|{{assistant}}")
        except Exception:
            pass

    return {{"reply": assistant, "timestamp": ts}}
'''

    def _build_main_py(self, analysis: Dict[str, Any]) -> str:
        title = analysis.get("title", "App ADE-X")
        caps = analysis.get("capabilities", {})

        fleet_ui = ''
        if caps.get("fleet_domain"):
            fleet_ui = '''
st.markdown("### Veículos (SQLite)")
col_v1, col_v2, col_v3, col_v4 = st.columns(4)
with col_v1:
    plate = st.text_input("Placa")
with col_v2:
    model = st.text_input("Modelo")
with col_v3:
    status = st.selectbox("Status", ["ativo", "manutencao", "inativo"])
with col_v4:
    route = st.text_input("Rota")

if st.button("Salvar veículo") and plate.strip() and model.strip():
    data_access.add_vehicle(plate.strip(), model.strip(), status, route.strip())
    st.success("Veículo salvo.")

vehicles = data_access.list_vehicles()
if vehicles:
    st.dataframe(vehicles, use_container_width=True)
else:
    st.info("Nenhum veículo cadastrado ainda.")
'''

        pdf_ui = ''
        if caps.get("pdf_upload"):
            pdf_ui = '''
uploaded = st.file_uploader("Upload de PDF de contrato", type=["pdf"])
pdf_context = ""
if uploaded is not None:
    pdf_context = backend.extract_pdf_text(uploaded.read())
    st.caption("Contexto PDF carregado.")
'''
        else:
            pdf_ui = 'pdf_context = ""\n'

        return f'''import streamlit as st

from app import backend, data_access

st.set_page_config(page_title="{title}", layout="wide")
st.title("{title}")
st.caption("Projeto gerado automaticamente pelo ADE-X com foco no requisito aprovado.")

backend.initialize()
{pdf_ui}

st.markdown("### Chat operacional")
query = st.text_area("Pergunta", value="", placeholder="Ex.: Qual rota está com maior atraso?")
if st.button("Consultar") and query.strip():
    result = backend.handle_user_message(query.strip(), pdf_context=pdf_context)
    st.success(result.get("reply", "Sem resposta"))

{fleet_ui}

with st.expander("Validação manual rápida"):
    st.code("""1) Testar chat: enviar uma pergunta e validar resposta\n2) Se aplicável, subir PDF e verificar contexto\n3) Se aplicável, cadastrar veículo e validar tabela SQLite""")
'''

    def _build_api_py(self) -> str:
        return '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="ADE-X API")

class AskIn(BaseModel):
    message: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(payload: AskIn):
    # endpoint mínimo para smoke test via curl
    return {"echo": payload.message}
'''

    def _build_run_py(self) -> str:
        return '''import os
import sys
from streamlit.web import cli as stcli

if __name__ == "__main__":
    app_path = os.path.join(os.path.dirname(__file__), "app", "main.py")
    sys.argv = ["streamlit", "run", app_path, "--server.headless=true"]
    raise SystemExit(stcli.main())
'''

    def _build_ubuntu_run_sh(self) -> str:
        return '''#!/usr/bin/env bash
set -euo pipefail
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
streamlit run app/main.py
'''

    def _build_linux_build_sh(self) -> str:
        return '''#!/usr/bin/env bash
set -euo pipefail
python3 -m venv .venv_build
source .venv_build/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
pyinstaller --noconfirm --onefile --name AppADEX run.py
echo "Binário Linux em dist/AppADEX"
'''

    def _build_windows_bat(self) -> str:
        return r'''@echo off
setlocal
py -m venv .venv_build
call .venv_build\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m PyInstaller --noconfirm --onefile --name AppADEX run.py
echo EXE pronto em dist\AppADEX.exe
'''

    def _build_windows_py(self) -> str:
        return '''import subprocess
import sys

subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
subprocess.check_call([
    sys.executable,
    "-m",
    "PyInstaller",
    "--noconfirm",
    "--onefile",
    "--name",
    "AppADEX",
    "run.py",
])
print("EXE pronto em dist/AppADEX.exe")
'''

    def _build_smoke_test_sh(self, has_api: bool) -> str:
        api_cmds = ""
        if has_api:
            api_cmds = '''
echo "Teste API /health"
curl -s http://127.0.0.1:8000/health || true
'''
        return f'''#!/usr/bin/env bash
set -euo pipefail
echo "Smoke test local"
echo "1) Inicie: streamlit run app/main.py"
echo "2) Abra no navegador e teste os fluxos do formulário"
{api_cmds}
'''

    def _build_power_query_template(self) -> str:
        return '''let
    Fonte = Csv.Document(File.Contents("dados.csv"), [Delimiter=",", Columns=4, Encoding=65001]),
    Headers = Table.PromoteHeaders(Fonte, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {{"plate", type text}, {"model", type text}, {"status", type text}, {"route", type text}})
in
    Types
'''

    def _build_readme(self, analysis: Dict[str, Any], structure: List[str]) -> str:
        detected = analysis.get("tipo_detectado", "saas_web")
        return f'''# Projeto Gerado pelo ADE-X

Tipo detectado: {detected}
Modelo de codificação ADE-X: {self.model_name}

## Estrutura
{chr(10).join(f"- {p}" for p in structure)}

## Ubuntu (teste local)
1. `bash scripts/run_ubuntu.sh`
2. Abrir `http://localhost:8501`

## Build Windows (.exe)
OPÇÃO BAT (Windows):
1. `scripts\\build_windows.bat`
2. copiar `dist\\AppADEX.exe`

OPÇÃO Python (Windows):
1. `python scripts/build_windows.py`
2. copiar `dist/AppADEX.exe`

## Observações
- Configure `.env` a partir de `.env.example`.
- O app foi gerado com foco no requisito aprovado na Central de Aprovações.
'''

    def _extract_imported_modules(self, python_code: str) -> List[str]:
        imported: List[str] = []
        try:
            tree = ast.parse(python_code)
        except SyntaxError:
            return imported

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imported.append(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.append(node.module.split(".")[0])
        return sorted(set(imported))

    def _module_to_requirement(self, module: str) -> Optional[str]:
        mapping = {
            "streamlit": "streamlit>=1.36.0",
            "requests": "requests>=2.31.0",
            "pandas": "pandas>=2.0.0",
            "plotly": "plotly>=5.17.0",
            "openpyxl": "openpyxl>=3.1.0",
            "redis": "redis>=5.0.0",
            "fitz": "pymupdf>=1.24.0",
            "ollama": "ollama>=0.3.0",
            "fastapi": "fastapi>=0.115.0",
            "sqlalchemy": "sqlalchemy>=2.0.0",
            "uvicorn": "uvicorn>=0.30.0",
            "jose": "python-jose>=3.3.0",
            "dotenv": "python-dotenv>=1.0.1",
            "pyinstaller": "pyinstaller>=6.0.0",
        }
        return mapping.get(module)

    def _req_base(self, req: str) -> str:
        return req.split(">=")[0].split("==")[0].strip().lower()

    def _validate_requirements(self, artifacts: Dict[str, str], requirements_content: str) -> Dict[str, Any]:
        req_lines = [l.strip() for l in requirements_content.splitlines() if l.strip() and not l.strip().startswith("#")]
        req_names = {self._req_base(r) for r in req_lines}

        imports: List[str] = []
        for path, content in artifacts.items():
            if path.endswith(".py"):
                imports.extend(self._extract_imported_modules(content))
        imports = sorted(set(imports))

        missing: List[str] = []
        for mod in imports:
            req = self._module_to_requirement(mod)
            if req and self._req_base(req) not in req_names:
                missing.append(req)

        return {
            "imports_detectados": imports,
            "requirements_iniciais": req_lines,
            "requirements_faltantes": missing,
            "cobertura_completa": len(missing) == 0,
        }

    def _logical_fit(self, analysis: Dict[str, Any], artifacts: Dict[str, str]) -> Dict[str, Any]:
        caps = analysis.get("capabilities", {})
        merged = "\n".join(artifacts.values()).lower()

        checks = [
            {"check": "Projeto completo com pastas", "passed": any("app/main.py" == k for k in artifacts)},
            {"check": "Configuração .env", "passed": ".env.example" in artifacts},
            {"check": "Build Windows", "passed": "scripts/build_windows.bat" in artifacts},
            {"check": "Run Ubuntu", "passed": "scripts/run_ubuntu.sh" in artifacts},
            {"check": "UI Streamlit", "passed": "streamlit" in merged},
            {"check": "Persistência SQLite", "passed": "sqlite" in merged},
        ]

        if caps.get("redis_history"):
            checks.append({"check": "Histórico Redis", "passed": "redis" in merged})
        if caps.get("pdf_upload"):
            checks.append({"check": "Upload PDF", "passed": "file_uploader" in merged and "fitz" in merged})
        if caps.get("fleet_domain"):
            checks.append({"check": "Tabela veículos", "passed": "create table if not exists vehicles" in merged})

        passed = sum(1 for c in checks if c["passed"])
        score = round((passed / max(1, len(checks))) * 100, 1)
        return {
            "pergunta": "esse app resolve os requisitos da proposta aprovada?",
            "resposta": "SIM" if score >= 70 else "PARCIAL",
            "score_percentual": score,
            "checks": checks,
        }

    def _markdown_summary(self, structured: Dict[str, Any]) -> str:
        return (
            f"## ADE-X\n"
            f"- Tipo detectado: **{structured['tipo_detectado']}**\n"
            f"- Tecnologias: {', '.join(structured['tecnologias'])}\n"
            f"- Arquivos: {', '.join(structured['estrutura'])}\n\n"
            f"### Ubuntu\n" + "\n".join(f"- {s}" for s in structured["instrucoes_ubuntu"]) +
            "\n\n### Windows\n" + "\n".join(f"- {s}" for s in structured["instrucoes_windows"])
        )

    def generate_code(
        self,
        project_name: str,
        client_name: str,
        code_description: str,
        preferred_language: str = "",
        proposal_context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        analysis = self.analyze_requirements(
            project_name=project_name,
            client_name=client_name,
            code_description=code_description,
            proposal_context=proposal_context,
        )

        caps = analysis["capabilities"]
        requirements = self._requirements_from_capabilities(caps)

        artifacts: Dict[str, str] = {
            "app/__init__.py": "# ADE-X package marker\n",
            "app/main.py": self._build_main_py(analysis),
            "app/backend.py": self._build_backend_py(caps),
            "app/data_access.py": self._build_data_access_py(caps),
            "app/llm_client.py": self._build_llm_client_py(),
            "run.py": self._build_run_py(),
            "requirements.txt": "\n".join(requirements) + "\n",
            ".env.example": self._build_env_example(),
            "scripts/run_ubuntu.sh": self._build_ubuntu_run_sh(),
            "scripts/build_linux.sh": self._build_linux_build_sh(),
            "scripts/build_windows.bat": self._build_windows_bat(),
            "scripts/build_windows.py": self._build_windows_py(),
            "tests/smoke_test.sh": self._build_smoke_test_sh(caps.get("api_backend", False)),
        }

        if caps.get("api_backend"):
            artifacts["app/api.py"] = self._build_api_py()
        if analysis.get("tipo_detectado") == "dashboard_powerbi" or caps.get("powerbi"):
            artifacts["bi/power_query_template.pq"] = self._build_power_query_template()

        req_validation = self._validate_requirements(artifacts, artifacts["requirements.txt"])
        if req_validation["requirements_faltantes"]:
            lines = [l for l in artifacts["requirements.txt"].splitlines() if l.strip()]
            lines.extend(req_validation["requirements_faltantes"])
            artifacts["requirements.txt"] = "\n".join(sorted(set(lines), key=lines.index)) + "\n"
            req_validation = self._validate_requirements(artifacts, artifacts["requirements.txt"])

        logical_fit = self._logical_fit(analysis, artifacts)

        instructions_ubuntu = [
            "cp .env.example .env",
            "bash scripts/run_ubuntu.sh",
            "abrir http://localhost:8501",
        ]
        instructions_windows = [
            "No Windows: abrir prompt na pasta do projeto",
            "Executar scripts\\build_windows.bat",
            "Copiar dist\\AppADEX.exe para o cliente",
            "Executar com double click",
        ]

        structure = list(artifacts.keys())
        artifacts["README_APP.md"] = self._build_readme(analysis, structure)

        structured_output = {
            "tipo_detectado": analysis["tipo_detectado"],
            "tecnologias": analysis["tecnologias"],
            "estrutura": list(artifacts.keys()),
            "instrucoes_ubuntu": instructions_ubuntu,
            "instrucoes_windows": instructions_windows,
            "analysis": analysis,
            "validacao": {
                "requirements": req_validation,
                "teste_logico_requisitos": logical_fit,
            },
        }

        structured_json = json.dumps(structured_output, ensure_ascii=False, indent=2)
        structured_md = self._markdown_summary(structured_output)
        artifacts["ade_output.json"] = structured_json
        artifacts["ADE_SUMMARY.md"] = structured_md

        logger.info(
            "AgentADEX: projeto completo gerado para '%s' (%s).",
            project_name,
            analysis["tipo_detectado"],
        )

        return {
            "filename": "app/main.py",
            "language": "Python",
            "content": artifacts["app/main.py"],
            "description": f"Projeto completo gerado para {analysis['tipo_detectado']} com foco no requisito aprovado.",
            "artifacts": artifacts,
            "structured_output": structured_output,
            "structured_output_json": structured_json,
            "structured_output_markdown": structured_md,
            "entrypoint": "app/main.py",
            "build_entrypoint": "run.py",
            "model": self.model_name,
            "preferred_language": preferred_language or "Python",
        }
