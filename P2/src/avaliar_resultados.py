import csv
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(BASE_DIR, "results", "resultados_p2_basico.csv")

AVALIACOES = {
    "T1": {"nota": 2, "obs": "Recusa correta (não inventou), mas não responde à pergunta. Sem RAG, o modelo não tem acesso ao edital."},
    "T2": {"nota": 2, "obs": "Recusa correta. Documentos não estão disponíveis sem o contexto do edital."},
    "T3": {"nota": 2, "obs": "Recusa correta. Nota mínima não disponível sem o documento."},
    "T4": {"nota": 2, "obs": "Recusa correta. Condição de prioridade não disponível sem o documento."},
    "T5": {"nota": 3, "obs": "Perfeito! A resposta esperada era justamente a recusa, e o modelo acertou."},
    "T6": {"nota": 2, "obs": "Recusa correta, mas não informa quantidade de bolsas e duração."},
}

def avaliar():
    with open(CSV_PATH, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    for row in rows:
        caso_id = row["id"]
        avaliacao = AVALIACOES.get(caso_id, {"nota": "", "obs": ""})
        row["nota"] = avaliacao["nota"]

        obs = avaliacao["obs"]
        if row["config"] == "B" and "RESPOSTA:" in row["resposta"]:
            obs += " | Config B: resposta estruturada, mas truncada em alguns casos."
        row["observacao"] = obs

    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"[ok] Notas e observações preenchidas em: {CSV_PATH}")
    print(f"Total de linhas atualizadas: {len(rows)}")

if __name__ == "__main__":
    avaliar()