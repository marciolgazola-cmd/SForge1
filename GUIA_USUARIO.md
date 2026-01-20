# Guia de Uso - CognitoLink (SForge1)

## Visao Geral

CognitoLink e a interface principal da Synapse Forge. Ele conecta o usuario ao MOAI e aos agentes de IA para gerenciar propostas, projetos, codigo, relatorios e documentacao.

## Inicializacao

```bash
cd /home/marcio-gazola/SForge1
streamlit run cognitolink.py
```

Acesse `http://localhost:8501`.

## Navegacao

A sidebar contem as paginas:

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

## 1) Dashboard Executivo

Exibe KPIs de propostas e projetos, valor estimado aprovado, atividade dos agentes e logs recentes do MOAI.

## 2) Entrada de Requisitos

1. Preencha **Nome do Projeto**, **Nome do Cliente** e **Problema de Negocio**.
2. Complete campos opcionais (objetivos, funcionalidades, restricoes, publico-alvo).
3. Clique em **Gerar Proposta via MOAI**.

Se o Ollama estiver indisponivel, a tela mostrara erro de conexao.

## 3) Central de Aprovacoes

- Abas: **Pendentes**, **Aprovadas**, **Rejeitadas**.
- Acoes principais: **Aprovar**, **Rejeitar**, **Editar**, **Visualizar Completo**, **Excluir**.
- Ao aprovar, um projeto e criado e o MOAI inicia a orquestracao.

## 4) Linha do Tempo do Projeto

- Selecione um projeto para ver progresso, fases e logs relacionados.
- Exibe status por fase e eventos do MOAI.

## 5) Gestao de Projetos

- Visualize detalhes do projeto e proposta original.
- Edite nome, cliente, status e progresso.
- Edite campos da proposta vinculada.
- Opcao de excluir projeto + proposta e artefatos.

## 6) Relatorios Detalhados

- **Comercial**: volume de propostas e valores estimados.
- **Qualidade e Testes (AQT)**: relatorio gerado sob demanda.
- **Seguranca e Auditoria (ASE)**: relatorio gerado sob demanda.
- **Monitoramento Geral (AMS)**: resumo global.

## 7) Comunicacao com MOAI

Chat direto com o MOAI, com historico persistido. O resultado depende da disponibilidade do Ollama.

## 8) Modulo de Documentacao

- Gere documentacao tecnica ou manual do usuario (ADO).
- Selecione um documento salvo para visualizar.

## 9) Visualizador de Codigo

- Gere codigo sob demanda via ADE-X.
- Selecione um arquivo para visualizar.
- Crie workspaces isolados para teste de snippets.
- Opcional: gerar executavel para Python (mesmo sistema do cliente).

## 10) Gestao de Infraestrutura e Backup

- Status de infraestrutura via AID.
- Politica de backups e status simulado.
- Acoes: backup manual e agendar teste de restauracao.

## 11) Sobre

Breve descricao institucional da Synapse Forge e do papel do MOAI.

