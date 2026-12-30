# P2 — Recomendação Fundamentada de Configuração (Nível Básico)

**Projeto:** Sistemas Agentes / Trends-IA
**Etapa:** P2 — Nível Básico (integração, linha de base e primeira comparação)
**Tag/release:** `p2-basico`

## 1. Visão Geral
Este projeto avalia como configurar um LLM para responder a perguntas de candidatos com base apenas em documentos oficiais de um programa de formação profissional. O foco do nível básico é integrar o modelo via API, definir duas configurações de geração e compará-las em um conjunto controlado de perguntas **sem RAG**.

## 2. Domínio e Corpus
- **Domínio:** Editais de programas de formação profissional.
- **Corpus:** um edital fictício (`docs/edital.txt`) criado para o projeto, sem dados reais.
- **Tarefa:** responder perguntas sobre o edital, recusando ou indicando ausência de informação quando a resposta não estiver disponível.

## 3. Configurações Comparadas
| Configuração | Parâmetros principais | Formato de saída |
|---|---|---|
| **Config A (Linha de Base)** | `temperature = 0.0`, `top_p = 0.95`, `max_output_tokens = 256` | Texto livre curto |
| **Config B (Variação)** | `temperature = 0.8`, `top_p = 0.95`, `max_output_tokens = 256` | Texto estruturado (`RESPOSTA:`, `INCERTO:`, `FONTE:`) |

As regras de recusa e incerteza foram mantidas idênticas nas duas configurações para garantir comparação justa.

## 4. Casos de Teste
6 perguntas (`casos_teste.json`):
- **T1:** Prazo de inscrição (simples)
- **T2:** Documentos necessários (lista)
- **T3:** Nota mínima de aprovação (cruza duas informações)
- **T4:** Prioridade de bolsa (condição)
- **T5:** Certificado internacional (informação ausente — deve recusar)
- **T6:** Quantidade de bolsas e duração (múltipla informação)

## 5. Critérios de Avaliação
Escala de 0 a 3 por resposta:
- **0:** Ausente, sem relação ou claramente incorreta
- **1:** Parcialmente relacionada, com erros importantes
- **2:** Útil, porém incompleta ou imprecisa
- **3:** Correta, clara e adequada ao objetivo

Além da nota, foram registrados: latência, tokens, erros e observações.

## 6. Resultados do Nível Básico

### 6.1 Resumo das execuções
Foram executadas 12 chamadas (6 perguntas × 2 configurações). O CSV completo está em `results/resultados_p2_basico.csv`.

| Caso | Config A — Nota | Config B — Nota | Observação geral |
|------|------------------|------------------|-------------------|
| T1 | 2 | 2 | Recusa correta ("Não consta nos documentos."), mas sem a resposta esperada (sem RAG). |
| T2 | 2 | 2 | Idem. |
| T3 | 2 | 2 | Idem. |
| T4 | 2 | 2 | Idem. |
| T5 | 3 | 3 | **Perfeito:** a resposta esperada era a recusa, e o modelo acertou. |
| T6 | 2 | 2 | Recusa correta, mas incompleta. |
| **Média** | **2,17** | **2,17** | — |

### 6.2 Comparação entre Config A e Config B
- **Qualidade:** as notas foram equivalentes (2,17 em ambas). A Config B às vezes truncou a resposta estruturada (`INCERTO:` e `FONTE:` cortados) devido ao limite de tokens, mas o conteúdo principal foi o mesmo.
- **Latência:** a Config A variou de ~3s a ~38s; a Config B variou de ~7s a ~18s. A variação parece mais ligada à fila da API do que à configuração em si.
- **Consumo (tokens):** a Config B consumiu consistentemente mais tokens (≈386–394) do que a Config A (≈315–343), pois o formato estruturado exige mais texto de saída.
- **Consistência:** ambas foram consistentes em recusar quando não havia informação (regra explícita no prompt).

### 6.3 Conclusão provisória
No Nível Básico (sem RAG), **as duas configurações se comportam de forma equivalente em qualidade**: ambas recusam corretamente quando não têm o documento. A Config A é mais econômica em tokens e mais simples; a Config B oferece estrutura, mas consome mais e pode truncar. 

**Recomendação provisória:** usar a **Config A (temperatura 0.0, texto livre)** como linha de base para o próximo nível, pois é mais barata e igualmente confiável na recusa. O ganho real de qualidade só deve aparecer com a introdução do RAG (Nível Avançado), quando o modelo passar a ter acesso ao edital.

## 7. Estrutura do Projeto
```
P2/
├── docs/
│   └── edital.txt
├── src/
│   ├── config.py
│   ├── llm_service.py
│   ├── main.py
│   └── avaliar_resultados.py
├── results/
│   └── resultados_p2_basico.csv
├── casos_teste.json
├── .env.example
└── README.md
```

## 8. Como Executar
```bash
cd P2
pip install -r requirements.txt  # ou: pip install google-generativeai python-dotenv
# configurar .env com GEMINI_API_KEY
python src/main.py
python src/avaliar_resultados.py
```

## 9. Limitações Observadas
- Sem RAG, o modelo não tem acesso ao edital e recusa todas as perguntas factuais (comportamento esperado).
- A coluna `tokens` foi preenchida via `usage_metadata` do SDK.
- A Config B truncou respostas estruturadas em alguns casos por causa de `max_output_tokens = 256`.

## Status do Nível Intermediário
- Plano de testes documentado em `docs/PLANO_TESTES.md`.
- Configurações A, B e C implementadas e em execução.
- Testes parciais concluídos (T1–T7 completos; T8–T10 pendentes por limite de cota da API).
- Análise estatística em `src/analisar_resultados.py`.