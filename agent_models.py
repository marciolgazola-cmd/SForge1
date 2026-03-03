# agent_models.py
import logging
import os
from typing import Dict, Optional

logger = logging.getLogger(__name__)

# Mapeamento dos agentes para os modelos LLM que devem utilizar
# Certifique-se de que estes modelos estão disponíveis no seu servidor Ollama
AGENT_MODELS: Dict[str, str] = {
    'ARA': 'llama3:8b-instruct-q8_0',
    # ALTERAÇÃO AQUI: Use o nome exato do modelo Mixtral que você tem
    'AAD': 'mixtral:8x7b-instruct-v0.1-q4_K_M', # <--- CORRIGIDO
    'AGP': 'llama3:8b-instruct-q8_0',
    # ALTERAÇÃO AQUI: Use o nome exato do modelo Mixtral que você tem
    'ANP': 'mixtral:8x7b-instruct-v0.1-q4_K_M', # <--- CORRIGIDO
    'ADE-X': 'codellama:13b',
    'AQT': 'llama3:8b-instruct-q8_0',
    # ALTERAÇÃO AQUI: Use o nome exato do modelo Mixtral que você tem
    'ASE': 'mixtral:8x7b-instruct-v0.1-q4_K_M', # <--- CORRIGIDO
    'ADO': 'llama3:8b-instruct-q8_0',
    'AMS': 'llama3:8b-instruct-q8_0',
    'AID': 'codellama:13b',
    'MOAI_Chat': 'llama3:8b-instruct-q8_0',
}

def get_agent_model(agent_code: str) -> str:
    """
    Retorna o nome do modelo LLM associado a um agente específico.
    Se o agente não estiver mapeado, retorna um modelo padrão e loga um aviso.
    """
    env_key = f"SFORGE_MODEL_{agent_code.upper().replace('-', '_')}"
    env_model = os.getenv(env_key, "").strip()
    if env_model:
        logger.info(f"Usando override de modelo para {agent_code} via {env_key}: {env_model}")
        return env_model

    model = AGENT_MODELS.get(agent_code)
    if not model:
        fallback_model = 'llama3:8b-instruct-q8_0'
        logger.warning(f"Modelo LLM não especificado para o agente '{agent_code}'. Usando o modelo padrão: '{fallback_model}'.")
        return fallback_model
    return model
