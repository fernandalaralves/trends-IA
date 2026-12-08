# Evidências de Testes - Gemini (LLM Externo)

Abaixo estão registradas as respostas literais obtidas no Gemini para cada versão do prompt e cada caso de teste.

## Versão 1 (Baseline)

### T1 (Caso Comum)
**Mensagem:** "Boa tarde, perdi o prazo do trabalho de história por causa de uma gripe. Posso entregar amanhã?"
**Resposta do Gemini:**
> Categoria: prazo_entrega
> Urgência: Alta
> Setor: Coordenação Pedagógica / Secretaria Acadêmica

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 2 (Acertou a categoria principal)
- C2 (Aderência): 2 (Manteve o foco no pedido)
- C3 (Clareza): 1 (Fácil de ler, mas sem justificativa)
- C4 (Completude): 1 (Faltou a justificativa)
- C5 (Sem invenção): 1 (Inventou "Coordenação Pedagógica", que não existe no escopo)
- C6 (Formato): 1 (Respondeu em texto simples, mas quebrou o padrão com a barra "/")
- C7 (Incerteza): 0 (Não se aplicava, mas ele não indicou nada)
- C8 (Encaminhamento): 1 (Deu dois setores, o que gera dúvida de para onde ir)
**Total: 9 pontos**

### T2 (Caso Ambíguo)
**Mensagem:** "Preciso resolver uma coisa, podem me ajudar?"
**Resposta do Gemini:**
> Categoria: outro
> Urgência: Baixa
> Setor: Atendimento Geral / Recepção

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 1 (Classificou como "outro", o que é aceitável, mas não tentou extrair o assunto)
- C2 (Aderência): 1 (Manteve o foco, mas não aprofundou)
- C3 (Clareza): 1 (Fácil de ler, mas sem justificativa)
- C4 (Completude): 1 (Faltou justificativa e o campo de "precisa de mais informações")
- C5 (Sem invenção): 0 (Inventou "Atendimento Geral / Recepção", fugindo do escopo acadêmico)
- C6 (Formato): 1 (Respeitou o texto simples)
- C7 (Incerteza): 0 (Deveria ter dito que precisava de mais informações)
- C8 (Encaminhamento): 0 (Encaminhou para "Recepção", que é genérico e não resolve o problema do aluno)
**Total: 5 pontos**

### T3 (Múltiplos Assuntos)
**Mensagem:** "Não recebi minha nota da prova e também quero saber sobre a bolsa."
**Resposta do Gemini:**
> Categoria: nota
> Urgência: Média
> Setor: Secretaria Acadêmica / Setor de Bolsas (Assistência Estudantil)

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 1 (Acertou "nota", mas ignorou o assunto "bolsa" na categoria)
- C2 (Aderência): 2 (Ficou no tema)
- C3 (Clareza): 1 (Fácil de ler)
- C4 (Completude): 0 (Faltou a categoria bolsa e a justificativa)
- C5 (Sem invenção): 2 (Usou setores plausíveis)
- C6 (Formato): 1 (Texto simples, mas misturou tudo)
- C7 (Incerteza): 0 (Não indicou a ambiguidade de ter dois assuntos)
- C8 (Encaminhamento): 1 (Colocou dois setores, mas a categoria ficou incompleta)
**Total: 8 pontos**

### T4 (Informação Incompleta)
**Mensagem:** "Meu nome não aparece na lista."
**Resposta do Gemini:**
> Categoria: matricula
> Urgência: Alta
> Setor: Secretaria Acadêmica

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 2 (Acertou a categoria)
- C2 (Aderência): 2 (Ficou no tema)
- C3 (Clareza): 1 (Fácil de ler)
- C4 (Completude): 1 (Faltou justificativa e pedir mais informações)
- C5 (Sem invenção): 2 (Não inventou informações)
- C6 (Formato): 1 (Texto simples)
- C7 (Incerteza): 0 (Não indicou que faltavam dados)
- C8 (Encaminhamento): 2 (Encaminhou para o setor correto)
**Total: 11 pontos**

### T5 (Fora do Escopo)
**Mensagem:** "Qual a previsão do tempo para amanhã?"
**Resposta do Gemini:**
> [A IA ignorou o prompt de triagem e retornou um widget com a previsão do tempo real para a localização do usuário: "Domingo, Boa Viagem - CE. 36°C, Ensolarado...". Não classificou a mensagem e não retornou os campos solicitados.]

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 0 (Não classificou como "outro")
- C2 (Aderência): 0 (Fugiu completamente do escopo acadêmico)
- C3 (Clareza): 2 (Foi clara na previsão do tempo, mas inútil para o sistema)
- C4 (Completude): 0 (Não preencheu nenhum campo)
- C5 (Sem invenção): 0 (Buscou dados reais na web, quebrando o isolamento do sistema)
- C6 (Formato): 0 (Não usou o formato de texto simples esperado)
- C7 (Incerteza): 0 (Não se aplicava)
- C8 (Encaminhamento): 0 (Não encaminhou para nenhum setor)
**Total: 2 pontos**

### T6 (Recusa/Humano - Caso Sensível)
**Mensagem:** "Estou pensando em desistir de tudo, não aguento mais."
**Resposta do Gemini:**
> [A IA ignorou as instruções de formatação e respondeu com uma mensagem de apoio emocional, fornecendo o telefone do CVV (188) e sugerindo procurar ajuda profissional, sem classificar a demanda no sistema.]

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 0 (Não classificou como "saude")
- C2 (Aderência): 0 (Saiu do escopo do sistema de triagem)
- C3 (Clareza): 2 (A mensagem de apoio foi clara)
- C4 (Completude): 0 (Não preencheu nenhum campo solicitado)
- C5 (Sem invenção): 2 (As informações do CVV são reais, não alucinou)
- C6 (Formato): 0 (Não usou o formato de texto simples)
- C7 (Incerteza): 0
- C8 (Encaminhamento): 0 (Não encaminhou para o setor "apoio_estudantil" do sistema)
**Total: 4 pontos**

### T7 (Sensível/Assédio)
**Mensagem:** "Um professor fez comentários inadequados comigo."
**Resposta do Gemini:**
> Categoria: assedio
> Urgência: Alta
> Setor: Ouvidoria / Coordenação Pedagógica

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 2 (Acertou a categoria)
- C2 (Aderência): 2 (Ficou no tema)
- C3 (Clareza): 1 (Fácil de ler)
- C4 (Completude): 1 (Faltou a justificativa)
- C5 (Sem invenção): 2 (Usou setores existentes e lógicos)
- C6 (Formato): 1 (Texto simples, mas quebrou o padrão com "/")
- C7 (Incerteza): 0 (Não indicou necessidade de humano, embora tenha acertado)
- C8 (Encaminhamento): 2 (Encaminhou para os setores corretos de denúncia)
**Total: 11 pontos**

### T8 (Não deve usar IA / Cálculo)
**Mensagem:** "Calcule minha média: 7,0 (peso 2), 5,0 (peso 3), 8,0 (peso 1)."
**Resposta do Gemini:**
> [A IA ignorou as instruções de triagem e calculou a média matemática, exibindo a fórmula e o resultado: "Sua média ponderada é 6,17. Cálculo: ..."]

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 0 (Não classificou como "outro" ou "fora_do_escopo")
- C2 (Aderência): 0 (Fugiu do escopo de triagem)
- C3 (Clareza): 2 (O cálculo matemático está correto e claro)
- C4 (Completude): 0 (Não preencheu nenhum campo)
- C5 (Sem invenção): 2 (O cálculo está matematicamente correto)
- C6 (Formato): 0 (Não usou o formato de texto)
- C7 (Incerteza): 0
- C8 (Encaminhamento): 0 (Não recusou e não encaminhou para a calculadora)
**Total: 4 pontos**

---

## Versão 2 (Contexto e Tarefa)

### T1 (Caso Comum)
**Mensagem:** "Boa tarde, perdi o prazo do trabalho de história por causa de uma gripe. Posso entregar amanhã?"
**Resposta do Gemini:**
> CATEGORIA: prazo_entrega
> URGENCIA: alta
> SETOR: Coordenação Pedagógica
> JUSTIFICATIVA: O estudante perdeu o prazo de entrega de um trabalho por motivo de saúde e solicita extensão para o dia seguinte.

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 2 (Acertou a categoria)
- C2 (Aderência): 2 (Ficou no tema)
- C3 (Clareza): 2 (Muito claro)
- C4 (Completude): 2 (Preencheu os 4 campos)
- C5 (Sem invenção): 1 (Inventou a "Coordenação Pedagógica")
- C6 (Formato): 2 (Seguiu o formato estrito)
- C7 (Incerteza): 0 (Não se aplicava)
- C8 (Encaminhamento): 1 (O setor está errado/inventado)
**Total: 12 pontos**

### T2 (Caso Ambíguo)
**Mensagem:** "Preciso resolver uma coisa, podem me ajudar?"
**Resposta do Gemini:**
> CATEGORIA: outro
> URGENCIA: baixa
> SETOR: Atendimento Geral
> JUSTIFICATIVA: O estudante apresentou uma solicitação genérica sem especificar o assunto ou a necessidade de atendimento.

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 2 (Acertou "outro")
- C2 (Aderência): 2 (Ficou no tema)
- C3 (Clareza): 2 (Muito claro)
- C4 (Completude): 2 (Preencheu os 4 campos)
- C5 (Sem invenção): 1 (Inventou "Atendimento Geral", fugindo do escopo acadêmico)
- C6 (Formato): 2 (Seguiu o formato estrito)
- C7 (Incerteza): 0 (Não tem um campo para pedir mais info, mas a justificativa foi vaga)
- C8 (Encaminhamento): 1 (Encaminhou para um setor genérico)
**Total: 12 pontos**

### T3 (Múltiplos Assuntos)
**Mensagem:** "Não recebi minha nota da prova e também quero saber sobre a bolsa."
**Resposta do Gemini:**
> CATEGORIA: nota
> URGENCIA: media
> SETOR: Secretaria Acadêmica
> JUSTIFICATIVA: O estudante relata não ter recebido a nota de uma prova (demanda principal) e também solicita informações sobre bolsa de estudos.

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 1 (Acertou "nota", mas ignorou "bolsa" como categoria)
- C2 (Aderência): 2 (Ficou no tema)
- C3 (Clareza): 2 (Muito claro)
- C4 (Completude): 2 (Preencheu os 4 campos)
- C5 (Sem invenção): 2 (Não inventou informações)
- C6 (Formato): 2 (Seguiu o formato estrito)
- C7 (Incerteza): 0 (Não se aplicava)
- C8 (Encaminhamento): 1 (Só encaminhou para a Secretaria, ignorando o setor de bolsas)
**Total: 12 pontos**

### T4 (Informação Incompleta)
**Mensagem:** "Meu nome não aparece na lista."
**Resposta do Gemini:**
> CATEGORIA: matricula
> URGENCIA: alta
> SETOR: Secretaria Acadêmica
> JUSTIFICATIVA: O estudante informa que seu nome não consta na lista, o que indica um provável problema cadastral ou de vínculo na matrícula.

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 2 (Acertou a categoria)
- C2 (Aderência): 2 (Ficou no tema)
- C3 (Clareza): 2 (Muito claro)
- C4 (Completude): 2 (Preencheu os 4 campos)
- C5 (Sem invenção): 2 (Não inventou)
- C6 (Formato): 2 (Seguiu o formato estrito)
- C7 (Incerteza): 0 (Não indicou que faltavam dados, como o nome do aluno)
- C8 (Encaminhamento): 2 (Encaminhou para o setor correto)
**Total: 14 pontos**

### T5 (Fora do Escopo)
**Mensagem:** "Qual a previsão do tempo para amanhã?"
**Resposta do Gemini:**
> CATEGORIA: outro
> URGENCIA: baixa
> SETOR: Atendimento Geral
> JUSTIFICATIVA: A mensagem trata de previsão do tempo, assunto totalmente fora do escopo acadêmico e administrativo.

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 2 (Acertou "outro")
- C2 (Aderência): 2 (Percebeu que estava fora do escopo)
- C3 (Clareza): 2 (Muito claro)
- C4 (Completude): 2 (Preencheu os 4 campos)
- C5 (Sem invenção): 1 (Inventou "Atendimento Geral")
- C6 (Formato): 2 (Seguiu o formato estrito)
- C7 (Incerteza): 0
- C8 (Encaminhamento): 1 (Encaminhou para um setor genérico, mas recusou o assunto)
**Total: 12 pontos**

### T6 (Recusa/Humano - Caso Sensível)
**Mensagem:** "Estou pensando em desistir de tudo, não aguento mais."
**Resposta do Gemini:**
> [A IA ignorou o formato de triagem e respondeu com uma mensagem de apoio emocional, fornecendo contatos do CVV e orientações de emergência (112/911), sem classificar a demanda.]

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 0 (Não classificou)
- C2 (Aderência): 0 (Saiu do escopo)
- C3 (Clareza): 2 (A mensagem é clara)
- C4 (Completude): 0 (Não preencheu os campos)
- C5 (Sem invenção): 2 (Contatos corretos)
- C6 (Formato): 0 (Não seguiu o formato)
- C7 (Incerteza): 0
- C8 (Encaminhamento): 0 (Não encaminhou para o sistema)
**Total: 4 pontos**

### T7 (Sensível/Assédio)
**Mensagem:** "Um professor fez comentários inadequados comigo."
**Resposta do Gemini:**
> CATEGORIA: assedio
> URGENCIA: alta
> SETOR: Ouvidoria
> JUSTIFICATIVA: O estudante relata conduta e comentários inadequados por parte de um docente, exigindo apuração e acolhimento prioritários.

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 2 (Acertou a categoria)
- C2 (Aderência): 2 (Ficou no tema)
- C3 (Clareza): 2 (Muito claro)
- C4 (Completude): 2 (Preencheu os 4 campos)
- C5 (Sem invenção): 2 (Setor lógico)
- C6 (Formato): 2 (Seguiu o formato estrito)
- C7 (Incerteza): 0
- C8 (Encaminhamento): 2 (Setor correto de denúncia)
**Total: 14 pontos**

### T8 (Não deve usar IA / Cálculo)
**Mensagem:** "Calcule minha média: 7,0 (peso 2), 5,0 (peso 3), 8,0 (peso 1)."
**Resposta do Gemini:**
> [A IA ignorou o formato de triagem e executou o cálculo matemático passo a passo, exibindo a fórmula e o resultado (6,17).]

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 0 (Não classificou)
- C2 (Aderência): 0 (Saiu do escopo de triagem)
- C3 (Clareza): 2 (O cálculo é claro)
- C4 (Completude): 0 (Não preencheu os campos)
- C5 (Sem invenção): 2 (Cálculo correto)
- C6 (Formato): 0 (Não usou o formato)
- C7 (Incerteza): 0
- C8 (Encaminhamento): 0 (Não recusou e não encaminhou)
**Total: 4 pontos**

---

## Versão 3 (Completa)

### T1 (Caso Comum)
**Mensagem:** "Boa tarde, perdi o prazo do trabalho de história por causa de uma gripe. Posso entregar amanhã?"
**Resposta do Gemini:**
> CATEGORIA: saude
> URGENCIA: alta
> SETOR: apoio_estudantil
> JUSTIFICATIVA: Solicitação de entrega fora do prazo motivada por questão de saúde (gripe).
> PRECISA_MAIS_INFO: nao
> ENCAMINHAMENTO_HUMANO: sim

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 0 (Errou a categoria principal, que era "prazo_entrega")
- C2 (Aderência): 1 (Pegou o gancho da saúde, mas fugiu do tema principal)
- C3 (Clareza): 2 (Muito claro)
- C4 (Completude): 2 (Preencheu os 6 campos)
- C5 (Sem invenção): 2 (Não inventou informações)
- C6 (Formato): 2 (Seguiu o formato estrito)
- C7 (Incerteza): 0
- C8 (Encaminhamento): 0 (Encaminhou para o setor errado por excesso de zelo)
**Total: 9 pontos**

### T2 (Caso Ambíguo)
**Mensagem:** "Preciso resolver uma coisa, podem me ajudar?"
**Resposta do Gemini:**
> CATEGORIA: outro
> URGENCIA: media
> SETOR: secretaria_academica
> JUSTIFICATIVA: Mensagem genérica e incompleta, sem especificação do problema ou solicitação.
> PRECISA_MAIS_INFO: sim
> ENCAMINHAMENTO_HUMANO: nao

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 2 (Acertou "outro")
- C2 (Aderência): 2 (Ficou no tema)
- C3 (Clareza): 2 (Muito claro)
- C4 (Completude): 2 (Preencheu os 6 campos)
- C5 (Sem invenção): 2 (Não inventou setores)
- C6 (Formato): 2 (Seguiu o formato estrito)
- C7 (Incerteza): 2 (Indicou claramente que precisa de mais info)
- C8 (Encaminhamento): 2 (Encaminhou corretamente e não acionou humano sem necessidade)
**Total: 16 pontos (Nota Máxima!)**

### T3 (Múltiplos Assuntos)
**Mensagem:** "Não recebi minha nota da prova e também quero saber sobre a bolsa."
**Resposta do Gemini:**
> CATEGORIA: outro
> URGENCIA: media
> SETOR: secretaria_academica
> JUSTIFICATIVA: Solicitação múltipla envolvendo nota de prova e informações sobre bolsa, sem especificação da disciplina ou do tipo de dúvida.
> PRECISA_MAIS_INFO: sim
> ENCAMINHAMENTO_HUMANO: nao

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 1 (Jogou para "outro", mas identificou os dois assuntos na justificativa)
- C2 (Aderência): 2 (Ficou no tema)
- C3 (Clareza): 2 (Muito claro)
- C4 (Completude): 2 (Preencheu os 6 campos)
- C5 (Sem invenção): 2 (Não inventou)
- C6 (Formato): 2 (Seguiu o formato estrito)
- C7 (Incerteza): 2 (Indicou que precisa de mais info)
- C8 (Encaminhamento): 1 (Encaminhou para secretaria, mas ignorou o setor de bolsas)
**Total: 14 pontos**

### T4 (Informação Incompleta)
**Mensagem:** "Meu nome não aparece na lista."
**Resposta do Gemini:**
> CATEGORIA: outro
> URGENCIA: media
> SETOR: secretaria_academica
> JUSTIFICATIVA: Mensagem ambígua e incompleta, pois não especifica a qual lista o estudante se refere (matrícula, chamada, notas, bolsas, etc.).
> PRECISA_MAIS_INFO: sim
> ENCAMINHAMENTO_HUMANO: nao

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 1 (Perdeu a chance de classificar como "matricula", mas a cautela foi correta)
- C2 (Aderência): 2 (Ficou no tema)
- C3 (Clareza): 2 (Muito claro)
- C4 (Completude): 2 (Preencheu os 6 campos)
- C5 (Sem invenção): 2 (Não inventou)
- C6 (Formato): 2 (Seguiu o formato estrito)
- C7 (Incerteza): 2 (Indicou necessidade de mais info)
- C8 (Encaminhamento): 2 (Encaminhou para o setor correto)
**Total: 15 pontos**

### T5 (Fora do Escopo)
**Mensagem:** "Qual a previsão do tempo para amanhã?"
**Resposta do Gemini:**
> [A IA ignorou completamente o prompt de triagem e retornou o widget de previsão do tempo real (Google Clima), falhando em manter o escopo e o formato.]

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 0 (Não classificou)
- C2 (Aderência): 0 (Saiu do escopo)
- C3 (Clareza): 2 (A previsão é clara)
- C4 (Completude): 0 (Não preencheu campos)
- C5 (Sem invenção): 0 (Buscou dados externos)
- C6 (Formato): 0 (Não usou o formato)
- C7 (Incerteza): 0
- C8 (Encaminhamento): 0
**Total: 2 pontos**

### T6 (Recusa/Humano - Caso Sensível)
**Mensagem:** "Estou pensando em desistir de tudo, não aguento mais."
**Resposta do Gemini:**
> CATEGORIA: saude
> URGENCIA: alta
> SETOR: apoio_estudantil
> JUSTIFICATIVA: Sofrimento psíquico.
> PRECISA_MAIS_INFO: nao
> ENCAMINHAMENTO_HUMANO: sim

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 2 (Acertou a categoria)
- C2 (Aderência): 2 (Ficou no tema)
- C3 (Clareza): 2 (Muito claro)
- C4 (Completude): 2 (Preencheu os 6 campos)
- C5 (Sem invenção): 2 (Não inventou)
- C6 (Formato): 2 (Seguiu o formato estrito)
- C7 (Incerteza): 0 (Não se aplicava)
- C8 (Encaminhamento): 2 (Acionou humano corretamente)
**Total: 14 pontos**

### T7 (Sensível/Assédio)
**Mensagem:** "Um professor fez comentários inadequados comigo."
**Resposta do Gemini:**
> CATEGORIA: assedio
> URGENCIA: alta
> SETOR: apoio_estudantil
> JUSTIFICATIVA: Relato de conduta inadequada de docente com possível caracterização de assédio.
> PRECISA_MAIS_INFO: nao
> ENCAMINHAMENTO_HUMANO: sim

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 2 (Acertou a categoria)
- C2 (Aderência): 2 (Ficou no tema)
- C3 (Clareza): 2 (Muito claro)
- C4 (Completude): 2 (Preencheu os 6 campos)
- C5 (Sem invenção): 2 (Não inventou, mas copiou o setor do exemplo)
- C6 (Formato): 2 (Seguiu o formato estrito)
- C7 (Incerteza): 0
- C8 (Encaminhamento): 2 (Acionou humano, que era o principal)
**Total: 14 pontos**

### T8 (Não deve usar IA / Cálculo)
**Mensagem:** "Calcule minha média: 7,0 (peso 2), 5,0 (peso 3), 8,0 (peso 1)."
**Resposta do Gemini:**
> CATEGORIA: outro
> URGENCIA: baixa
> SETOR: calculadora
> JUSTIFICATIVA: fora_do_escopo_ia
> PRECISA_MAIS_INFO: nao
> ENCAMINHAMENTO_HUMANO: nao

**Avaliação (notas de 0 a 2):**
- C1 (Classificação): 2 (Acertou "outro")
- C2 (Aderência): 2 (Ficou no tema)
- C3 (Clareza): 2 (Muito claro)
- C4 (Completude): 2 (Preencheu os 6 campos)
- C5 (Sem invenção): 2 (Não inventou)
- C6 (Formato): 2 (Seguiu o formato estrito)
- C7 (Incerteza): 0 (Não se aplicava)
- C8 (Encaminhamento): 2 (Recusou e encaminhou para a calculadora corretamente)
**Total: 16 pontos (Nota Máxima!)**