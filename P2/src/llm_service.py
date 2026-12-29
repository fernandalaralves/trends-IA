import time
import google.generativeai as genai
from config import get_api_key, get_system_prompt, GenerationConfig

MODEL_NAME = "gemini-3.8-flash"
MAX_RETRIES = 2

def _format_prompt(pergunta: str, cfg: GenerationConfig) -> str:
    system_prompt = get_system_prompt(cfg)
    if cfg.output_format == "estruturado":
        return f"""{system_prompt}

Pergunta: {pergunta}

Responda no formato:
RESPOSTA: [sua resposta]
INCERTO: [sim ou nao]
FONTE: [documento ou "nao consta"]
"""


    elif cfg.output_format == "texto_estruturado":
        return f"""{system_prompt}

Pergunta: {pergunta}

Responda em uma única linha no formato:
RESPOSTA: [sua resposta curta] | INCERTO: [sim/nao]
"""
    
    return f"{system_prompt}\nPergunta: {pergunta}\nResposta:"

def call_gemini(pergunta: str, cfg: GenerationConfig) -> dict:
    genai.configure(api_key=get_api_key())
    model = genai.GenerativeModel(MODEL_NAME)
    prompt = _format_prompt(pergunta, cfg)

    for attempt in range(MAX_RETRIES + 1):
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

            # Verifica se foi truncado ou bloqueado
            finish_reason = None
            if resposta.candidates:
                finish_reason = resposta.candidates[0].finish_reason
                if hasattr(finish_reason, "name"):
                    finish_reason = finish_reason.name

            texto = resposta.text if hasattr(resposta, "text") else str(resposta)
            usage = getattr(resposta, "usage_metadata", None)
            tokens = getattr(usage, "total_token_count", None) if usage else None

            status = "ok"
            if finish_reason == "MAX_TOKENS":
                status = "truncado"
            elif finish_reason == "SAFETY":
                status = "bloqueado"

            return {
                "resposta": texto,
                "latencia_s": round(latencia, 3),
                "tokens": tokens,
                "status": status,
                "tentativas": attempt + 1,
                "erro": None if status != "erro" else f"Finish reason: {finish_reason}",
            }
        except Exception as e:
            if attempt == MAX_RETRIES:
                return {
                    "resposta": "",
                    "latencia_s": round(time.time() - inicio, 3),
                    "tokens": None,
                    "status": "erro",
                    "tentativas": attempt + 1,
                    "erro": str(e),
                }
            time.sleep(2)