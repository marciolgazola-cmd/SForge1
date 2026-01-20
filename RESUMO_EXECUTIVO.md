# Resumo Executivo - Synapse Forge (SForge1)

## Objetivo

Consolidar uma plataforma unificada para transformar requisitos de clientes em propostas e projetos com apoio de agentes de IA, fornecendo visibilidade executiva, controle operacional e geracao de artefatos tecnicos.

## Componentes Principais

- **CognitoLink (Streamlit)**: interface principal para operacao e governanca.
- **MOAI (SynapseForgeBackend)**: orquestracao de agentes, persistencia e automacoes.
- **Agentes Especializados**:
  - **ARA**: analise de requisitos
  - **AAD**: arquitetura e design
  - **AGP**: estimativas e marcos
  - **ANP**: proposta comercial
  - **ADE-X**: geracao de codigo
  - **AQT**: qualidade e testes
  - **ASE**: seguranca e auditoria
  - **ADO**: documentacao
  - **AMS**: monitoramento
  - **AID**: infraestrutura e backup

## Fluxo de Negocio

1. **Entrada de Requisitos**: captura dados do cliente.
2. **Proposta**: ANP consolida informacoes de ARA/AAD/AGP.
3. **Aprovacao**: proposta aprovada vira projeto.
4. **Orquestracao**: AID prepara ambiente e backups; ADE-X gera codigo inicial.
5. **Operacao**: relatorios, documentacao e monitoramento gerados sob demanda.

## Funcionalidades em Destaque

- Dashboard executivo com KPIs e logs recentes.
- Central de aprovacoes com edicao e exclusao.
- Timeline de fases e logs por projeto.
- Gestao de projetos com edicao de proposta associada.
- Relatorios de qualidade, seguranca e monitoramento.
- Visualizador de codigo com workspaces isolados para testes.
- Modulo de documentacao automatizada (ADO).
- Gestao de infraestrutura e backups (AID).
- Chat operacional com MOAI.

## Persistencia e Dados

- Banco SQLite (`synapse_forge.db`) com propostas, projetos, codigo, relatorios, logs, chat e workspaces.

## Dependencias Criticas

- **Ollama** local para geracao de conteudo.
- Modelos configurados em `agent_models.py`.

## Status Atual

- Interface e backend integrados.
- Fluxo principal operacional (requisitos -> proposta -> projeto).
- Geracao de artefatos sob demanda (codigo, relatorios, documentacao).
- Checklist de testes manuais disponivel em `CHECKLIST_TESTES.md`.

