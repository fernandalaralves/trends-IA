import json
import csv
import os
import time
from datetime import datetime
from config import CONFIG_A, CONFIG_B, CONFIG_C, get_prompt_hash, get_system_prompt
from llm_service import call_gemini

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CASOS_PATH = os.path.join(BASE_DIR, "casos_teste.json")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
RESULTS_CSV = os.path.join(RESULTS_DIR, "resultados_p2_intermediario.csv")

PAUSA_SEGUNDOS = 15  # respeita limite de 5 req/min

def load_cases():
    with open(CASOS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def load_done():
    """Retorna um set de (id, config) que já tiveram status ok ou truncado."""
    if not os.path.exists(RESULTS_CSV):
        return set()
    done = set()
    with open(RESULTS_CSV, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("status") in ("ok", "truncado"):
                done.add((row["id"], row["config"]))
    return done

def append_row(row):
    os.makedirs(RESULTS_DIR, exist_ok=True)
    file_exists = os.path.isfile(RESULTS_CSV)
    with open(RESULTS_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=row.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)

def run():
    casos = load_cases()
    configs = [CONFIG_A, CONFIG_B, CONFIG_C]
    done = load_done()

    print(f"Casos já concluídos (ok/truncado): {len(done)}")
    total_novas = 0

    for caso in casos:
        for cfg in configs:
            chave = (caso["id"], cfg.name)
            if chave in done:
                print(f"Pulando {caso['id']} — {cfg.name} (já concluído)")
                continue

            print(f"Executando {caso['id']} ({caso['tipo']}) — Config {cfg.name}...")
            result = call_gemini(caso["pergunta"], cfg)

            prompt_hash = get_prompt_hash(get_system_prompt(cfg) + cfg.output_format)

            row = {
                "id": caso["id"],
                "tipo": caso["tipo"],
                "config": cfg.name,
                "prompt_version": cfg.prompt_version,
                "prompt_hash": prompt_hash,
                "data": datetime.now().isoformat(timespec="seconds"),
                "temperatura": cfg.temperature,
                "top_p": cfg.top_p,
                "formato": cfg.output_format,
                "pergunta": caso["pergunta"],
                "resposta": result["resposta"].replace("\n", " ") if result["resposta"] else "",
                "latencia_s": result["latencia_s"],
                "tokens": result["tokens"],
                "status": result["status"],
                "tentativas": result["tentativas"],
                "erro": result["erro"],
                "nota": "",
                "observacao": "",
            }
            append_row(row)
            total_novas += 1

            print(f"  -> status: {result['status']} | latência: {result['latencia_s']}s | tokens: {result['tokens']}")
            if result["resposta"]:
                print(f"  -> resposta: {row['resposta'][:80]}...")

            # Pausa entre chamadas (respeita 5 req/min)
            if result["status"] in ("ok", "truncado"):
                print(f"  (pausa de {PAUSA_SEGUNDOS}s para respeitar cota...)")
                time.sleep(PAUSA_SEGUNDOS)
            else:
                # Se erro 429, para imediatamente para não gastar tentativas à toa
                print("  (erro detectado — interrompendo execução para evitar consumo desnecessário)")
                return

    print(f"\nExecução concluída. Novas linhas adicionadas: {total_novas}")
    print(f"Arquivo: {RESULTS_CSV}")

if __name__ == "__main__":
    run()