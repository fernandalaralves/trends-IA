import json
import csv
import os
from datetime import datetime
from config import CONFIG_A, CONFIG_B
from llm_service import call_gemini

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CASOS_PATH = os.path.join(BASE_DIR, "casos_teste.json")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
RESULTS_CSV = os.path.join(RESULTS_DIR, "resultados_p2_basico.csv")

def load_cases():
    with open(CASOS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_row(row):
    os.makedirs(RESULTS_DIR, exist_ok=True)
    file_exists = os.path.isfile(RESULTS_CSV)
    with open(RESULTS_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=row.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)

def run():
    casos = load_cases()
    configs = {"A": CONFIG_A, "B": CONFIG_B}
    for caso in casos:
        for nome, cfg in configs.items():
            print(f"Executando {caso['id']} — Config {nome}...")
            result = call_gemini(caso["pergunta"], cfg)
            row = {
                "id": caso["id"],
                "config": nome,
                "data": datetime.now().isoformat(timespec="seconds"),
                "temperatura": cfg.temperature,
                "top_p": cfg.top_p,
                "formato": cfg.output_format,
                "pergunta": caso["pergunta"],
                "resposta": result["resposta"],
                "latencia_s": result["latencia_s"],
                "tokens": result["tokens"],
                "erro": result["erro"],
                "nota": "",  # preencher manualmente
                "observacao": "",
            }
            save_row(row)
            print("  -> resposta:", result["resposta"][:80].replace("\n", " "))
            print("  -> latência:", result["latencia_s"], "s | tokens:", result["tokens"])
    print(f"\nResultados salvos em: {RESULTS_CSV}")

if __name__ == "__main__":
    run()