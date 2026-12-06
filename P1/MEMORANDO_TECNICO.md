# MEMORANDO TÉCNICO — P1

**Projeto:** Sistemas Agentes / Trends-IA
**Autora:** Fernanda Lara Alves de Oliveira
**Título da Análise:** Triagem de Demandas Acadêmicas e Governança de IA: Uma Abordagem Iterativa e Baseada em Riscos

---

## 1. Sumário Executivo
Este memorando consolida a análise de viabilidade para a implantação de um sistema de apoio acadêmico com Inteligência Artificial (LLM). A proposta original (um bloco único de IA) foi decomposta em funcionalidades. Após experimentos controlados, concluiu-se que a IA **não deve ser usada para decisões finais** (cálculos, aprovações), mas **pode atuar como copiloto na triagem de mensagens**, desde que sob estrita revisão humana e com fortes mitigações de riscos éticos e legais.

## 2. Funcionalidades Analisadas e Decisões
O escopo foi dividido em 7 atividades. Foquei nas três mais críticas:
- **A — Triagem/Classificação de mensagens:** A IA lê o texto livre e categoriza a dúvida do aluno.
- **C — Cálculo de média:** Regra determinística (aprovação/reprovação).
- **G — Encaminhamento de caso sensível:** Detecção de saúde/assédio.

## 3. Metodologia e Iteração de Prompts
Testei 3 versões de prompt para a Triagem (funcionalidade A) usando o **Gemini (Google)** como provedor externo substituto (devido à indisponibilidade do ambiente institucional Docker).
- **V1 (Baseline):** Sem contexto. A IA gerou "textões", ignorou o formato e tentou calcular médias.
- **V2 (Contexto e Formato):** A IA passou a respeitar a estrutura de texto estrita (chave-valor), mas ainda falhava em recusar cálculos matemáticos e casos sensíveis.
- **V3 (Regras e Exemplos):** Adicionei exemplos de casos sensíveis, regras de recusa e campos de incerteza. A IA acertou os casos críticos, mas sofreu de "esquecimento de contexto" (tentou buscar clima na internet) e "excesso de zelo" (tratou uma gripe como emergência de saúde).

## 4. Critérios de Avaliação e Resultados
Foram definidos 8 critérios (C1 a C8) antes dos testes. Avaliei 8 casos (comum, ambíguo, múltiplos assuntos, incompleto, fora do escopo, saúde, assédio e cálculo).
- **V1 média:** 6,75/16.
- **V2 média:** 11,75/16.
- **V3 média:** 12,5/16.
**Conclusão dos testes:** A IA é imprevisível sem instruções rígidas. Ela não é confiável para cálculos matemáticos e sua barreira de segurança (safety filters) pode ignorar o sistema para dar conselhos humanos (o que é bom eticamente, mas quebra o fluxo do sistema).

## 5. Análise de Riscos e Mitigações
| Risco | Mitigação Concreta |
|-------|--------------------|
| Vazamento de dados sensíveis (LGPD) para o Google. | Exigir o uso do LLM self-hosted institucional (Docker) em produção. Anonimizar nomes/CPFs antes do envio. |
| Cálculo errado de média gerando injustiça. | **Hard block** no código: o LLM é proibido de fazer contas. Encaminhar para calculadora determinística. |
| Falha em identificar risco de vida (suicídio). | Regra de código (fora do LLM): se houver palavras-chave (ex: "desistir", "morrer"), acionar plantão humano imediatamente. |
| Viés de classificação. | Auditoria humana por amostragem semanal e monitoramento de falsos positivos/negativos. |

## 6. Recomendação Final
1. **Triagem de Mensagens (A):** **Usar IA com revisão humana.** A IA organiza a fila, mas o humano lê e responde.
2. **Cálculo de Média (C):** **Solução não baseada em IA.** Uso de planilha/fórmula.
3. **Casos Sensíveis (G):** **Usar IA com revisão humana.** (Com as regras de bloqueio de código citadas acima).
4. **Outras (B, D, F):** **Não implementar nas condições atuais** (falta integração com banco de dados).

## 7. Proposta de Piloto (Baixo Risco)
- **Escopo:** Triagem do canal "Fale Conosco" da Secretaria.
- **Dados:** Apenas o texto da mensagem (anonimizado).
- **Limites:** A IA apenas categoriza; o humano responde ao aluno.
- **Critério de Interrupção:** Se 1 caso sensível for classificado erroneamente sem intervenção humana, o piloto é suspenso.
- **Condição de Expansão:** Acerto de classificação ≥ 85% em 1 mês.

## 8. Anexos e Evidências
- [README Básico](./README.md)
- [README Intermediário com os testes e prompts](./intermediario/README.md)
- [Evidências brutas dos testes no Gemini](./intermediario/evidencias_testes.md)
- [README Avançado com riscos detalhados](./avancado/README.md)