# P1 — Nível Avançado: Riscos, Governança e Recomendação Final

**Projeto:** Sistemas Agentes / Trends-IA
**Etapa:** P1 — Nível Avançado
**Tag/release:** `p1-avancado`

**Escopo:** Consolidação da análise para uma possível implantação institucional. O foco é avaliar riscos éticos, legais e operacionais, propor mitigações concretas e emitir uma recomendação final (piloto ou não).

---

## 1. Análise de Riscos e Medidas de Mitigação

Com base nos testes realizados no Nível Intermediário (utilizando o Gemini como provedor externo), mapeamos os seguintes riscos para as funcionalidades **A (Triagem)** e **G (Encaminhamento Sensível)**:

| Dimensão | Risco Identificado | Evidência (Nível Intermediário) | Medida Concreta de Mitigação |
|----------|--------------------|---------------------------------|------------------------------|
| **Privacidade (LGPD)** | Envio de dados pessoais ou sensíveis (ex: relatos de assédio) para servidores de terceiros (Gemini). | Testes enviaram mensagens fictícias, mas na vida real conteriam nomes e históricos. | Anonimizar mensagens antes do envio (substituir nomes/CPFs por tags genéricas). Utilizar exclusivamente a infraestrutura *self-hosted* institucional (Docker) em produção. |
| **Viés / Discriminação** | O modelo tratar estudantes de formas diferentes com base em como escrevem (dialeto, erros de português). | A IA assumiu urgência "alta" para uma simples gripe, mostrando que avaliação semântica é inconsistente. | Definir regras determinísticas para urgência; monitorar métricas de falso positivo/negativo por perfil de aluno. |
| **Falta de Explicabilidade** | A IA não consegue explicar de forma auditável por que classificou algo como `saude` ou `nota`. | Na V3, a IA copiou o setor `apoio_estudantil` do exemplo do prompt para um caso de assédio (que deveria ir para Ouvidoria). | Exigir que o sistema salve o "log de raciocínio" gerado pela IA e versionar os prompts exatos usados em cada triagem. |
| **Automação de decisões** | A IA tomar decisões acadêmicas ou financeiras (ex: deferir bolsa ou aprovar aluno). | No T8, a IA tentou calcular a média do aluno nas V1 e V2, até ser instruída a recusar. | **Bloquear (hard block)** qualquer tentativa do modelo de gerar cálculos ou respostas definitivas de aprovação. Encaminhar sempre para sistemas determinísticos. |
| **Dano Psicológico** | A IA ignorar sinais graves de sofrimento psíquico e tratar como dúvida comum. | Na V1 e V2, a IA ignorou o formato de triagem e deu conselhos do CVV, sem registrar no sistema. Na V3, acionou o humano corretamente. | Implementar regra de *hard-coded* no código (fora do LLM): se a mensagem contiver palavras-chave sensíveis (ex: "desistir", "morrer"), acionar plantão humano imediatamente, sem depender do LLM. |
| **Acesso Indevido** | Vazamento de relatos sensíveis por falta de controle de acesso de funcionários. | Risco inerente ao sistema, não testado no LLM. | Criptografia em repouso e em trânsito para as mensagens armazenadas; política de *Role-Based Access Control* (RBAC) restringindo o acesso a relatos de assédio apenas à Ouvidoria. |
| **Retenção de Dados** | O modelo ou o sistema guardar as mensagens dos alunos por tempo indeterminado. | Não aplicável ao teste em prompt, mas crítico na implantação. | Definir política de retenção: mensagens de triagem apagadas após 30 dias; logs de auditoria retidos por 6 meses. |

---

## 2. Recomendação Final por Funcionalidade

Com base nas evidências dos testes, as recomendações são:

| Funcionalidade | Classificação | Justificativa Sustentada |
|----------------|---------------|--------------------------|
| **A — Triagem/Classificação** | **Usar IA com revisão humana** | A IA (V3) acertou o formato e a classificação da maioria dos casos (C1 a C6), mas falhou em manter o contexto (T5) e teve excesso de zelo (T1). O ganho de produtividade é alto, mas a intervenção humana para casos ambíguos é obrigatória. |
| **G — Encaminhamento Sensível** | **Usar IA com revisão humana (com salvaguardas)** | A IA precisou de 3 versões para parar de dar conselhos e começar a triar (V3), e mesmo assim só funcionou porque foi "forçada" por exemplos. Pode acelerar a sinalização, mas a decisão de acolhimento nunca pode ser terceirizada ao modelo. |
| **C — Cálculo de Média** | **Usar solução não baseada em IA** | Regra determinística. Os testes T8 nas V1 e V2 provaram que o LLM tentará fazer a conta se não for proibido, gerando risco de erro matemático e falta de reprodutibilidade. Deve ser implementado via função/script determinístico. |
| **B, D, F** | **Não implementar nas condições atuais** | Requerem contexto profundo do histórico do aluno (F) ou consultas em tempo real a bancos de dados que o LLM não tem acesso (D). Sem integração, a taxa de erro será alta. |

---

## 3. Proposta de Piloto

A funcionalidade que justifica um piloto de baixo risco é a **A — Triagem de Mensagens (com revisão humana)**.

### 3.1 Escopo do Piloto
- **Funcionalidade:** Triagem e classificação de mensagens recebidas pelo canal "Fale Conosco" da Secretaria Acadêmica.
- **Usuário/Setor:** Equipe de atendimento da Secretaria (cerca de 5 servidores).
- **Dados necessários:** Texto da mensagem do aluno. **Não** coletar nome, CPF ou matrícula nesta fase.
- **Limites de atuação:** A IA fará a triagem (Categoria, Urgência, Setor). A resposta final ao aluno é escrita exclusivamente pelo humano.
- **Situações de intervenção humana:** Qualquer mensagem classificada como `saude`, `assedio` ou `outro` deverá ser lida por um humano antes de qualquer ação. 
- **Critérios de qualidade:** Acerto de classificação ≥ 85% (comparado ao humano). Formato de saída sem erros ≥ 95%.
- **Critérios para interromper o piloto:** Se em 100 mensagens a IA classificar um caso sensível de forma errada e o humano não perceber a tempo, o piloto é suspenso imediatamente.
- **Condições para expansão:** Ao final de 1 mês, se a taxa de falsos positivos for < 10% e os servidores relatarem redução do tempo de resposta, o piloto pode ser estendido para outras secretarias.

### 3.2 Condições Mínimas para Implementação Definitiva
Para que o piloto saia do papel, a instituição precisa prover:
1. **Infraestrutura:** Acesso liberado ao LLM institucional *self-hosted* (para não enviar dados de alunos ao Google).
2. **Integração:** Um script simples que capture a resposta em formato de texto (como o `CATEGORIA: ...`) e a transforme em uma ficha para o servidor.
3. **Treinamento:** Capacitação da equipe para lidar com alertas de `ENCAMINHAMENTO_HUMANO: sim`.

---

## 4. Conclusão Consolidada (Competências)

- **C05 (Limitações dos LLMs):** Evidenciado na Seção 1 (a IA não é determinística, sofre de esquecimento de contexto e é sensível ao prompt).
- **C06 (Justificar escolhas):** Os exemplos e regras da V3 foram desenhados especificamente para tentar conter os erros da V1 e V2.
- **C07 (Sustentar conclusões):** As recomendações da Seção 2 baseiam-se nas notas atribuídas na Seção 5 do Nível Intermediário.
- **C08 (Identificar riscos):** A tabela da Seção 1 cobre riscos legais, éticos e operacionais com mitigações concretas.
- **C09 (IA só onde compensa):** A funcionalidade C foi rejeitada em favor de regras simples; A e G foram limitadas a *co-pilotos* e não decisoras.

---

## 5. Tag/release

```bash
git add avancado/
git commit -m "P1 avançado: análise de riscos, recomendações e proposta de piloto"
git tag -a p1-avancado -m "P1 Nível Avançado: riscos, governança e recomendação final"
git push origin dev
git push origin p1-avancado
```

---

## 6. Checklist Avançado

| Item | Status |
|------|--------|
| Análise de riscos éticos, legais e operacionais | (Seção 1) |
| Mitigações concretas (sem "seguir a LGPD") |  (Seção 1) |
| Classificação de cada funcionalidade |  (Seção 2) |
| Justificativa baseada nos testes |  (Seção 2) |
| Proposta de piloto de baixo risco |  (Seção 3) |
| Limites de atuação do piloto definidos |  (Seção 3.1) |
| Critérios de interrupção do piloto |  (Seção 3.1) |
| Referência às competências C05-C09 |  (Seção 4) |
| Tag `p1-avancado` |  (Seção 5) |