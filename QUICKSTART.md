# Inicio Rapido - Synapse Forge (SForge1)

## 1) Preparar ambiente

```bash
cd /home/marcio-gazola/SForge1
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 2) Subir o Ollama

Certifique-se de que o Ollama esta rodando localmente:

```bash
ollama list
```

Modelos recomendados (ver `agent_models.py`):

```bash
ollama pull llama3:8b-instruct-q8_0
ollama pull mixtral:8x7b-instruct-v0.1-q4_K_M
ollama pull codellama:13b
```

## 3) Executar o CognitoLink

```bash
streamlit run cognitolink.py
```

Acesse: `http://localhost:8501`

## 4) Fluxo basico

1. **Entrada de Requisitos**: preencha dados e gere proposta.
2. **Central de Aprovacoes**: aprove ou edite a proposta.
3. **Gestao de Projetos**: acompanhe progresso, edite dados e proposta.
4. **Relatorios / Codigo / Documentacao**: gere sob demanda.

## Observacoes

- O banco `synapse_forge.db` e criado automaticamente.
- Se o Ollama estiver offline, algumas paginas funcionam em modo degradado (sem geracao de conteudo).
- Scripts auxiliares em `sforge_commands.sh` e `ollama_env_setup.sh` podem facilitar o setup.

