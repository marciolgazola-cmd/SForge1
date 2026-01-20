# Arquitetura e Diagramas - SForge1

## Visao Geral

```
┌─────────────────────────────────────────────────────────────┐
│                      CognitoLink (UI)                       │
│  Streamlit: dashboard, requisitos, aprovacoes, relatorios   │
└───────────────────────────┬─────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                 MOAI (SynapseForgeBackend)                  │
│  Orquestracao de agentes, persistencia, logs e automacoes   │
└───────────────┬──────────────────────────┬──────────────────┘
                │                          │
                ▼                          ▼
┌───────────────────────────┐   ┌─────────────────────────────┐
│     Agentes de IA          │   │   Persistencia (SQLite)     │
│ ARA/AAD/AGP/ANP/ADE-X/... │   │     synapse_forge.db         │
└───────────────────────────┘   └─────────────────────────────┘
                │
                ▼
┌───────────────────────────┐
│   LLM (Ollama local)       │
└───────────────────────────┘
```

## Fluxo de Geracao de Proposta

```
Usuario -> Entrada de Requisitos (CognitoLink)
   -> ANP orquestra ARA + AAD + AGP
   -> MOAI cria Proposal
   -> Proposta aparece na Central de Aprovacoes
```

## Fluxo Pos-Aprovacao

```
Proposta aprovada
   -> Projeto criado
   -> AID provisiona ambiente
   -> AID configura backups
   -> ADE-X gera codigo inicial
   -> Projeto avanca para 10% de progresso
```

## Fluxos Sob Demanda

- **Relatorios**: AQT, ASE e AMS geram relatorios quando solicitados.
- **Documentacao**: ADO gera documentos (tecnico/manual) conforme demanda.
- **Codigo**: ADE-X gera novos arquivos e o usuario pode criar workspaces de teste.

## Modulos da Interface (CognitoLink)

- Dashboard Executivo
- Entrada de Requisitos
- Central de Aprovacoes
- Linha do Tempo do Projeto
- Gestao de Projetos
- Relatorios Detalhados
- Comunicacao com MOAI
- Modulo de Documentacao
- Visualizador de Codigo
- Gestao de Infraestrutura e Backup
- Sobre

## Agentes e Responsabilidades

- **ARA**: analise e refinamento de requisitos.
- **AAD**: arquitetura, stack e modularizacao.
- **AGP**: estimativas de custo, prazo e marcos.
- **ANP**: compilacao da proposta comercial.
- **ADE-X**: geracao de codigo.
- **AQT**: relatorio de qualidade/testes.
- **ASE**: relatorio de seguranca.
- **ADO**: documentacao tecnica/usuario.
- **AMS**: monitoramento.
- **AID**: infraestrutura e backups.

## Banco de Dados (SQLite)

Tabelas principais:

- `proposals`
- `projects`
- `generated_code`
- `quality_reports`
- `security_reports`
- `documentation`
- `monitoring_summaries`
- `chat_history`
- `moai_logs`
- `test_workspaces`

## Workspaces de Teste

```
ADE-X gera codigo -> Visualizador de Codigo
   -> TestWorkspaceManager cria workspace isolado
   -> venv + requirements + comandos de execucao
   -> opcional: build de executavel (Python)
```

