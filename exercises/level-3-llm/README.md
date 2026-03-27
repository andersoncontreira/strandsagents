# Módulo 3 — Integração com LLMs

**Nível:** Intermediário
**Pré-requisito:** Módulo 2 concluído; acesso ao Amazon Bedrock habilitado na conta AWS

---

## Objetivo

Usar modelos de linguagem (LLMs) via Amazon Bedrock, aplicar técnicas de prompting estruturado e realizar orquestração básica entre agente e modelo.

---

## Contexto real

> A empresa quer integrar um LLM ao agente de suporte para gerar respostas mais naturais e contextualizadas. O time precisa aprender a configurar o modelo, estruturar prompts de forma profissional e controlar o comportamento do agente via system prompt.

---

## Conceitos abordados

- Amazon Bedrock como provedor de modelos
- Diferença entre model ID e inference profile
- System prompt vs. user prompt
- Prompting estruturado: few-shot, chain-of-thought
- Parâmetros de inferência: temperature, max_tokens, top_p
- Orquestração básica: sequência de chamadas ao modelo

---

## Exercícios

### 3.1 — Configuração do modelo via Bedrock

**Objetivo:** Configurar o agente para usar um modelo específico do Amazon Bedrock.

**Passo a passo:**
1. Habilitar acesso ao modelo desejado no console do Bedrock (ex: Claude 3.5 Sonnet)
2. Configurar o agente com o model ID correto e a região
3. Ajustar parâmetros básicos: `temperature`, `max_tokens`
4. Fazer uma chamada de teste e validar a resposta

**Modelos recomendados para o treinamento:**
- `anthropic.claude-3-5-sonnet-20241022-v2:0` — uso geral
- `anthropic.claude-3-haiku-20240307-v1:0` — uso em testes (menor latência/custo)

**Resultado esperado:** Agente responde usando o modelo configurado via Bedrock.

**Critério de validação:** Log ou print confirma o model ID usado na chamada.

**Desafio extra:** Compare o comportamento com `temperature=0` vs `temperature=0.9` para a mesma pergunta.

---

### 3.2 — Prompting estruturado

**Objetivo:** Criar system prompts profissionais que definem o comportamento, tom e limitações do agente.

**Passo a passo:**
1. Criar um system prompt que define o papel do agente (ex: "assistente técnico de suporte")
2. Adicionar instruções de formato de resposta (ex: responda sempre em JSON)
3. Adicionar restrições (ex: "não responda sobre temas fora do escopo técnico")
4. Testar com perguntas dentro e fora do escopo

**Técnicas a aplicar:**
- **Zero-shot:** instrução direta sem exemplos
- **Few-shot:** incluir 2-3 exemplos no prompt
- **Chain-of-thought:** pedir raciocínio passo a passo

**Resultado esperado:** Agente segue as instruções do system prompt consistentemente.

**Critério de validação:** Testes com pelo menos 5 perguntas diferentes validam o comportamento esperado.

**Desafio extra:** Crie um arquivo `prompts/system_prompts.py` com templates reutilizáveis para diferentes personas de agente.

---

### 3.3 — Orquestração básica

**Objetivo:** Encadear múltiplas chamadas ao agente para resolver tarefas compostas.

**Passo a passo:**
1. Criar um fluxo de 3 etapas: (a) classificar a solicitação, (b) buscar informação relevante, (c) gerar resposta final
2. Passar o output de cada etapa como contexto para a próxima
3. Tratar o caso em que uma etapa falha (fallback)
4. Medir e logar o tempo total de execução do fluxo

**Resultado esperado:** Agente executa o pipeline de 3 etapas e entrega resposta final coerente.

**Critério de validação:** Logs mostram as 3 etapas com inputs/outputs e tempo de execução.

**Desafio extra:** Adicione um mecanismo de retry com backoff exponencial para chamadas ao modelo.

---

## Arquivos esperados ao final do módulo

```
level-3-llm/
├── README.md
├── requirements.txt
├── bedrock_agent.py
├── prompts/
│   ├── system_prompts.py
│   └── templates.py
└── orchestration_flow.py
```

---

## Referências

- [Amazon Bedrock — Modelos suportados](https://docs.aws.amazon.com/bedrock/latest/userguide/models-supported.html)
- [Anthropic — Prompting guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Strands Agents — LLM integration](https://strandsagents.io/docs/llm)
