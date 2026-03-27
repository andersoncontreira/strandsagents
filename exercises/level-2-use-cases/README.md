# Módulo 2 — Primeiros casos de uso

**Nível:** Iniciante
**Pré-requisito:** Módulo 1 concluído

---

## Objetivo

Construir agentes com input/output estruturado, integrar com APIs externas e implementar logging básico para observabilidade inicial.

---

## Contexto real

> A equipe precisa criar um agente que responde a solicitações internas de suporte técnico, consultando uma API de tickets e retornando informações estruturadas. O objetivo é validar se o agente consegue orquestrar chamadas externas e retornar respostas úteis.

---

## Conceitos abordados

- Definição e uso de ferramentas (tools) customizadas
- Integração HTTP com APIs externas
- Estruturação de input/output (schemas, tipagem)
- Logging básico com o módulo `logging` do Python
- Tratamento de erros em ferramentas

---

## Exercícios

### 2.1 — Agente com input/output estruturado

**Objetivo:** Criar um agente que recebe um input estruturado (JSON) e retorna uma resposta formatada.

**Passo a passo:**
1. Definir um schema de entrada usando Pydantic (ex: `TicketRequest`)
2. Definir um schema de saída (ex: `TicketResponse`)
3. Criar um agente que valida o input, processa e retorna o output tipado
4. Testar com payloads válidos e inválidos

**Resultado esperado:** Agente valida o input e retorna JSON estruturado conforme o schema.

**Critério de validação:**
```bash
python structured_agent.py '{"ticket_id": "TKT-001", "priority": "high"}'
# Esperado: JSON de resposta com campos definidos no schema
```

**Desafio extra:** Adicione validação de campos obrigatórios e mensagens de erro descritivas.

---

### 2.2 — Integração com APIs externas

**Objetivo:** Criar uma ferramenta (tool) que faz chamadas HTTP e disponibilizá-la ao agente.

**Passo a passo:**
1. Criar uma tool `fetch_ticket_info` que consome uma API REST pública (ex: JSONPlaceholder)
2. Registrar a tool no agente
3. Testar o agente pedindo informações que ele só consegue obter via API
4. Lidar com timeouts e erros HTTP (status 4xx, 5xx)

**Resultado esperado:** O agente chama a tool automaticamente quando precisa de dados externos.

**Critério de validação:** Agente retorna dados reais da API dentro do contexto da conversa.

**Desafio extra:** Adicione cache simples (in-memory) para evitar chamadas repetidas à mesma API.

---

### 2.3 — Logging básico

**Objetivo:** Instrumentar o agente com logging estruturado para debug e auditoria.

**Passo a passo:**
1. Configurar o `logging` Python com formato JSON
2. Logar eventos relevantes: início da execução, chamadas a tools, erros, fim da execução
3. Separar logs de debug (desenvolvimento) e logs de info/warning (produção)
4. Redirecionar logs para arquivo e stdout simultaneamente

**Resultado esperado:** Execução do agente gera logs estruturados com timestamp, nível e mensagem.

**Critério de validação:**
```bash
python agent_with_logging.py 2>&1 | grep -E "(INFO|ERROR|DEBUG)"
```

**Desafio extra:** Use `structlog` para logging estruturado e adicione o `request_id` como contexto em todos os logs.

---

## Arquivos esperados ao final do módulo

```
level-2-use-cases/
├── README.md
├── requirements.txt
├── structured_agent.py
├── schemas.py
├── tools/
│   └── api_tool.py
└── agent_with_logging.py
```

---

## Referências

- [Pydantic — Documentação](https://docs.pydantic.dev/)
- [Strands Agents — Tools](https://strandsagents.io/docs/tools)
- [structlog — Structured logging](https://www.structlog.org/)
