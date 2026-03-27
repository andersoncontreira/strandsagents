# Módulo 8 — Operação e confiabilidade

**Nível:** Avançado
**Pré-requisito:** Módulo 7 concluído

---

## Objetivo

Instrumentar o agente com observabilidade completa (logs, métricas, traces), implementar estratégias de rollback e controle de versões para operação confiável em produção.

---

## Contexto real

> O agente está em produção e o time de operações precisa de visibilidade completa: detectar falhas rapidamente, entender o comportamento das chamadas ao LLM e reverter deployments problemáticos sem impacto ao usuário.

---

## Conceitos abordados

- Logging estruturado com correlação de requests (trace_id/request_id)
- Métricas com CloudWatch e alertas básicos
- Distributed tracing com OpenTelemetry → AWS X-Ray
- Estratégia de rollback: manual e automático
- Controle de versões de runtime do agente
- SLOs básicos para agentes (latência, disponibilidade, taxa de erro)

---

## Exercícios

### 8.1 — Logging estruturado e correlação

**Objetivo:** Implementar logging estruturado com propagação de contexto entre agente, tools e LLM.

**Passo a passo:**
1. Configurar `structlog` com output JSON
2. Criar um middleware que injeta `request_id` e `trace_id` em cada request
3. Propagar o contexto por todas as camadas (agente → tool → API externa)
4. Configurar CloudWatch Logs com log groups separados por ambiente

**Campos obrigatórios em cada log:**
```json
{
  "timestamp": "2026-03-27T14:00:00Z",
  "level": "INFO",
  "service": "strands-agent",
  "environment": "staging",
  "request_id": "req-abc123",
  "trace_id": "trace-xyz789",
  "event": "tool_called",
  "tool_name": "fetch_ticket_info",
  "duration_ms": 145
}
```

**Resultado esperado:** Todos os logs de uma requisição podem ser correlacionados pelo `request_id`.

**Critério de validação:**
```bash
# CloudWatch Logs Insights
fields @timestamp, request_id, event, duration_ms
| filter request_id = "req-abc123"
| sort @timestamp asc
```

**Desafio extra:** Configure alertas no CloudWatch para taxa de erros > 5% em 5 minutos.

---

### 8.2 — Distributed tracing com OpenTelemetry

**Objetivo:** Instrumentar o agente com OpenTelemetry para rastrear o fluxo completo de uma requisição.

**Passo a passo:**
1. Instalar `opentelemetry-sdk` e `opentelemetry-exporter-otlp`
2. Configurar o exporter para enviar traces ao AWS X-Ray via ADOT Collector
3. Criar spans para os eventos principais:
   - `agent.invoke` — invocação do agente
   - `llm.call` — chamada ao modelo
   - `tool.execute` — execução de cada tool
4. Validar traces no console do X-Ray

**Hierarquia de spans esperada:**
```
agent.invoke (root)
├── llm.call (model: claude-3-5-sonnet)
│   └── duration_ms: 450
├── tool.execute (tool: fetch_ticket)
│   └── duration_ms: 120
└── llm.call (model: claude-3-5-sonnet)
    └── duration_ms: 380
```

**Resultado esperado:** Trace completo visível no X-Ray com duração de cada etapa.

**Critério de validação:** X-Ray Service Map mostra o agente, o LLM e as tools como nós conectados.

**Desafio extra:** Adicione atributos customizados nos spans: `model_id`, `token_count`, `tool_name`.

---

### 8.3 — Estratégias de rollback

**Objetivo:** Implementar rollback manual e automático para o runtime do agente.

**Passo a passo:**
1. Criar um script `scripts/rollback.sh` que reverte para a versão anterior:
   - Atualiza o endpoint do agente para a versão anterior no Terraform
   - Executa smoke tests para validar
2. Configurar rollback automático no pipeline CD:
   - Smoke tests falham em staging → rollback automático
   - Deploy em prod com métricas de erro → CloudWatch Alarm → rollback
3. Documentar o runbook de rollback em `docs/runbook-rollback.md`

**Fluxo de rollback:**
```
Deploy nova versão (green)
    ↓
Smoke tests falham
    ↓
Rollback automático → versão anterior (blue)
    ↓
Alerta enviado ao time
    ↓
Análise de causa raiz
```

**Resultado esperado:** Script de rollback funcional que reverte em < 2 minutos.

**Critério de validação:** Simulação de falha nos smoke tests aciona rollback automaticamente.

**Desafio extra:** Configure um Dashboard no CloudWatch com os indicadores chave do agente (latência p95, taxa de erro, invocações/min).

---

### 8.4 — SLOs básicos

**Objetivo:** Definir e instrumentar SLOs (Service Level Objectives) básicos para o agente.

**Passo a passo:**
1. Definir 3 SLOs para o agente:
   - **Disponibilidade:** >= 99.5% de invocações bem-sucedidas (30 dias)
   - **Latência:** p95 <= 3 segundos
   - **Taxa de erro:** <= 1% de respostas com erro
2. Criar métricas customizadas no CloudWatch para cada SLO
3. Criar alarmes que disparam quando o SLO está em risco
4. Documentar em `docs/slos.md`

**Resultado esperado:** Dashboard com status dos SLOs atualizado em tempo real.

**Critério de validação:** Documentação dos SLOs está em `docs/slos.md` com critérios de alertas definidos.

**Desafio extra:** Calcule Error Budget (orçamento de erros) com base nos SLOs e crie uma política de congelamento de deploys quando o budget estiver < 10%.

---

## Arquivos esperados ao final do módulo

```
level-8-operations/
├── README.md
├── instrumentation/
│   ├── logging.py
│   └── tracing.py
├── scripts/
│   ├── rollback.sh
│   └── smoke_test.sh
└── docs/
    ├── runbook-rollback.md
    └── slos.md
```

---

## Referências

- [OpenTelemetry Python — Documentação](https://opentelemetry-python.readthedocs.io/)
- [AWS X-Ray — Instrumentação](https://docs.aws.amazon.com/xray/latest/devguide/xray-sdk-python.html)
- [structlog — Documentação](https://www.structlog.org/)
- [Google SRE Book — SLOs](https://sre.google/sre-book/service-level-objectives/)
