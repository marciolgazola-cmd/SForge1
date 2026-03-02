# SForge1 (Synapse Forge)

SForge1 e a base do Synapse Forge: uma plataforma com interface em Streamlit (CognitoLink) e um backend orquestrador (MOAI) para transformar requisitos em propostas, projetos, codigo, relatorios e documentacao usando agentes de IA.

## Visao geral

- **CognitoLink (UI)**: dashboard executivo, entrada de requisitos, aprovacao de propostas, timeline de projetos, gestao de projetos, relatorios, chat com MOAI, visualizador de codigo, documentacao e gestao de infra/backup.
- **MOAI (backend)**: orquestra agentes, persiste dados, gera codigo e relatorios sob demanda.
- **Agentes**: ARA, AAD, AGP, ANP, ADE-X, AQT, ASE, ADO, AMS, AID.
- **Persistencia**: SQLite (`synapse_forge.db`).
- **LLM**: Ollama local.

## Requisitos

- Python 3.10+ (recomendado 3.12)
- Ollama rodando localmente
- Modelos indicados em `agent_models.py` (ex.: `llama3`, `mixtral`, `codellama`)

Instale as dependencias:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Executar

```bash
streamlit run cognitolink.py
```

Acesse: `http://localhost:8501`

Opcao recomendada (garante venv + dependencias corretas):

```bash
./start_cognitolink.sh
```

## Estrutura principal

- `cognitolink.py`: interface Streamlit
- `MOAI.py`: backend e orquestracao
- `agent_*.py`: agentes especializados
- `data_models.py`: modelos Pydantic
- `database_manager.py`: persistencia SQLite
- `llm_simulator.py`: integracao com Ollama
- `test_workspace_manager.py`: workspaces isolados para testes de snippets
- `components/`: design system e componentes visuais reutilizáveis
  - `components/ui/design_tokens.py`: paleta e tokens (equivalente Tailwind config)
  - `components/ui/design_system.py`: layout raiz visual (tema, cards, tipografia)
  - `components/layout/sidebar.py`: navegação lateral
  - `components/layout/topbar.py`: cabeçalho com busca/comando/usuário
  - `components/marketing/landing.py`: página pública de landing
  - `components/auth/auth_views.py`: telas de login/registro

## Documentacao

- `QUICKSTART.md`: inicio rapido
- `GUIA_USUARIO.md`: guia da interface
- `ARQUITETURA_DIAGRAMAS.md`: arquitetura e fluxos
- `RESUMO_EXECUTIVO.md`: resumo de capacidades
- `SUMARIO_COMPLETO.md`: inventario de arquivos
- `CHECKLIST_TESTES.md`: checklist de validacao manual

## Scripts uteis

- `ollama_env_setup.sh`: variaveis de ambiente do Ollama
- `sforge_commands.sh`: comandos auxiliares
- `upgrade_mixtral.sh`: helper para atualizar modelo
