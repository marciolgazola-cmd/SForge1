# Checklist de Testes - CognitoLink / MOAI

Este checklist valida o fluxo principal e os modulos auxiliares. Execute com o Ollama ativo para cobertura completa.

## 1) Entrada de Requisitos

**Teste 1.1 - Formulario vazio**
- Passos: abrir "Entrada de Requisitos".
- Esperado: campos vazios, sem pre-preenchimento.

**Teste 1.2 - Validacao obrigatorios**
- Passos: deixar campos obrigatorios vazios e clicar em "Gerar Proposta".
- Esperado: erro informando falta de Nome do Projeto, Cliente e Problema de Negocio.

**Teste 1.3 - Geracao com dados validos**
- Passos: preencher obrigatorios e enviar.
- Esperado: spinner, proposta criada e redirecionamento para Central de Aprovacoes.

## 2) Central de Aprovacoes

**Teste 2.1 - Abas e contagem**
- Esperado: abas Pendentes/Aprovadas/Rejeitadas com contagens corretas.

**Teste 2.2 - Editar proposta**
- Passos: abrir proposta pendente, editar campos e salvar.
- Esperado: dados atualizados na visualizacao.

**Teste 2.3 - Aprovar proposta**
- Passos: aprovar proposta pendente.
- Esperado: proposta vai para Aprovadas e projeto e criado.

**Teste 2.4 - Rejeitar proposta**
- Passos: rejeitar proposta pendente.
- Esperado: proposta vai para Rejeitadas.

**Teste 2.5 - Excluir proposta**
- Passos: excluir proposta pendente/aprovada/rejeitada.
- Esperado: proposta removida e dados vinculados excluidos.

## 3) Dashboard Executivo

**Teste 3.1 - KPIs**
- Esperado: totais de propostas/projetos e valor aprovado exibidos.

**Teste 3.2 - Logs recentes**
- Esperado: lista de logs do MOAI (ou mensagem vazia se nao houver).

## 4) Gestao de Projetos

**Teste 4.1 - Visualizar detalhes**
- Passos: selecionar projeto.
- Esperado: dados basicos, progresso, proposta original.

**Teste 4.2 - Editar projeto**
- Passos: editar status/progresso/nome.
- Esperado: alteracoes persistidas.

**Teste 4.3 - Editar proposta associada**
- Passos: alterar campos da proposta na aba Editar.
- Esperado: campos atualizados na aba Proposta Original.

## 5) Linha do Tempo

**Teste 5.1 - Fases e logs**
- Passos: selecionar projeto.
- Esperado: fases com status e logs do projeto.

## 6) Relatorios Detalhados

**Teste 6.1 - Comercial**
- Esperado: metricas e grafico de propostas.

**Teste 6.2 - Qualidade (AQT)**
- Esperado: relatorio exibido ou mensagem de erro se LLM indisponivel.

**Teste 6.3 - Seguranca (ASE)**
- Esperado: relatorio exibido ou mensagem de erro.

**Teste 6.4 - Monitoramento (AMS)**
- Esperado: resumo global exibido.

## 7) Visualizador de Codigo

**Teste 7.1 - Gerar codigo**
- Passos: selecionar projeto e gerar novo codigo.
- Esperado: arquivo aparece na lista.

**Teste 7.2 - Criar workspace**
- Passos: selecionar arquivo e preparar workspace.
- Esperado: caminho do workspace + comandos exibidos.

**Teste 7.3 - Remover workspace**
- Esperado: workspace removido da lista.

## 8) Documentacao

**Teste 8.1 - Gerar documentacao**
- Passos: selecionar projeto e gerar documentacao.
- Esperado: arquivo listado e renderizado.

## 9) Infraestrutura e Backup

**Teste 9.1 - Status infra**
- Esperado: status geral e recursos exibidos.

**Teste 9.2 - Backup manual**
- Passos: executar backup manual.
- Esperado: mensagem de sucesso ou erro simulado.

**Teste 9.3 - Agendar restauracao**
- Esperado: mensagem de agendamento.

## 10) Comunicacao com MOAI

**Teste 10.1 - Chat**
- Passos: enviar mensagem no chat.
- Esperado: resposta do MOAI e historico atualizado.

