import time
import google.generativeai as genai
from config import CONFIG_A, CONFIG_B, SYSTEM_PROMPT, get_api_key, GenerationConfig

def _format_prompt(pergunta: str, cfg: GenerationConfig) -> str:
    if cfg.output_format == "estruturado":
        return f"""{SYSTEM_PROMPT}

Pergunta: {pergunta}

Responda no formato:
RESPOSTA: [sua resposta]
INCERTO: [sim ou nao]
FONTE: [documento ou "nao consta"]
"""
    return f"{SYSTEM_PROMPT}\nPergunta: {pergunta}\nResposta:"

def call_gemini(pergunta: str, cfg: GenerationConfig) -> dict:
    genai.configure(api_key=get_api_key())
    model = genai.GenerativeModel("gemini-3.8-flash")  

    prompt = _format_prompt(pergunta, cfg)
    inicio = time.time()
    try:
        resposta = model.generate_content(
            prompt,
            generation_config={
                "temperature": cfg.temperature,
                "top_p": cfg.top_p,
                "max_output_tokens": cfg.max_output_tokens,
            },
        )
        latencia = time.time() - inicio
        texto = resposta.text if hasattr(resposta, "text") else str(resposta)
        # Tokens 
        usage = getattr(resposta, "usage_metadata", None)
        tokens = getattr(usage, "total_token_count", None) if usage else None
        return {
            "resposta": texto,
            "latencia_s": round(latencia, 3),
            "tokens": tokens,
            "erro": None,
        }
    except Exception as e:
        return {
            "resposta": "",
            "latencia_s": round(time.time() - inicio, 3),
            "tokens": None,
            "erro": str(e),
        }