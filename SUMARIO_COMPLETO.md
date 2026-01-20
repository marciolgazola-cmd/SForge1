# Sumario Completo - SForge1

Este documento resume a estrutura atual do projeto, destacando os principais modulos, agentes, scripts e documentacao.

## Aplicacao Principal

- `cognitolink.py`: interface Streamlit com dashboard, requisitos, aprovacoes, timeline, gestao, relatorios, chat, codigo, documentacao e infra/backup.
- `MOAI.py`: backend de orquestracao (SynapseForgeBackend).

## Agentes

- `agent_ara.py`: analise de requisitos.
- `agent_aad.py`: arquitetura e design.
- `agent_agp.py`: estimativas e marcos.
- `agent_anp.py`: proposta comercial.
- `agent_adex.py`: geracao de codigo.
- `agent_aqt.py`: qualidade e testes.
- `agent_ase.py`: seguranca e auditoria.
- `agent_ado.py`: documentacao.
- `agent_ams.py`: monitoramento.
- `agent_aid.py`: infraestrutura e backup.
- `agent_models.py`: mapeamento de modelos por agente.

## Modelos e Persistencia

- `data_models.py`: modelos Pydantic.
- `database_manager.py`: SQLite e operacoes CRUD.
- `synapse_forge.db`: banco SQLite (gerado automaticamente).

## Infra LLM e Testes

- `llm_simulator.py`: integracao Ollama, controle de disponibilidade.
- `test_workspace_manager.py`: workspaces isolados para testar snippets.

## Frontend Estatico

- `index.html`, `style.css`, `script.js`: assets estaticos (nao usados pela UI Streamlit).
- `streamlit_theme.py`: tema customizado para Streamlit.

## Documentacao

- `README.md`: visao geral do projeto.
- `QUICKSTART.md`: inicio rapido.
- `GUIA_USUARIO.md`: guia completo da interface.
- `ARQUITETURA_DIAGRAMAS.md`: arquitetura e fluxos.
- `RESUMO_EXECUTIVO.md`: resumo executivo.
- `CHECKLIST_TESTES.md`: checklist manual.

## Scripts

- `ollama_env_setup.sh`: configuracoes Ollama.
- `sforge_commands.sh`: comandos utilitarios.
- `optimize.sh`, `upgrade_mixtral.sh`: helpers de otimizacao.

