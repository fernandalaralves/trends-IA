import os
from dotenv import load_dotenv
from dataclasses import dataclass

# Carrega as variáveis do arquivo .env
load_dotenv()

@dataclass
class GenerationConfig:
    temperature: float
    top_p: float
    max_output_tokens: int
    output_format: str

CONFIG_A = GenerationConfig(
    temperature=0.0,
    top_p=0.95,
    max_output_tokens=256,
    output_format="texto_livre"
)

CONFIG_B = GenerationConfig(
    temperature=0.8,
    top_p=0.95,
    max_output_tokens=256,
    output_format="estruturado"
)

SYSTEM_PROMPT = """Você é um assistente que responde perguntas sobre um edital de programa de formação profissional.
Regras:
- Use apenas o conhecimento que você possui sobre o documento fornecido (neste nível, o documento NÃO é fornecido no prompt).
- Se a resposta não estiver disponível, responda exatamente: "Não consta nos documentos."
- Não invente informações.
- Seja objetivo e claro.
"""

def get_api_key() -> str:
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise ValueError("GEMINI_API_KEY não definida no ambiente.")
    return key