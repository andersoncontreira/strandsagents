# Arquitetura de referência — AgentCore Deployment Strategy

Este documento descreve a arquitetura de referência usada como base para o treinamento. É inspirada em um projeto corporativo real com requisitos de segurança, escalabilidade e observabilidade em produção.

---

## Visão geral

A arquitetura é dividida em dois fluxos principais:

**Fluxo do usuário (User Flow):** autenticação → frontend → API Gateway → BFF/EKS → AgentCore Runtime → dados e LLMs → observabilidade.

**Fluxo de CI/CD (Dev Flow):** desenvolvedor → GitHub → validação → build/deploy → ambientes (dev/staging/prod).

O diagrama completo está em [`../prompts/solution-diagram-final.puml`](../prompts/solution-diagram-final.puml).

---

## Componentes principais

### Identidade e autenticação

| Componente | Papel |
|------------|-------|
| Enterprise IdP (SSO/OIDC) | Provedor de identidade corporativo |
| Amazon Cognito | Federation + emissão de JWT |
| API Gateway JWT Authorizer | Validação de token a cada request |

**Princípio:** identidade humana (JWT) é separada da identidade de workload (IAM Role). O agente nunca usa as credenciais do usuário.

---

### Runtime do agente

| Componente | Papel |
|------------|-------|
| AgentCore Runtime | Runtime gerenciado pela AWS (ZIP ou container) |
| AgentCore Identity | Propagação de claims JWT para o agente |
| IAM Execution Role | Role com least-privilege para o agente |

**Princípio:** EKS não gerencia o runtime do agente. AWS owns the execution environment. Endpoint sempre pinado — nunca `DEFAULT`.

---

### Orquestração (BFF no EKS)

| Componente | Papel |
|------------|-------|
| BFF / API Orchestration | Roteamento e orquestração de chamadas ao agente |
| Supporting Workloads | Workers, batch jobs, tooling |
| IRSA | Autenticação AWS por pod sem credenciais hardcoded |

---

### Dados

| Componente | Papel |
|------------|-------|
| Amazon RDS | Dados relacionais com filtro por usuário (RLS) |
| Amazon DynamoDB | Estado do agente e sessões |
| Secrets Manager | Segredos com escopo por ambiente |
| Amazon Bedrock | Foundation Models (Claude, Titan, etc.) |

---

### Observabilidade

| Componente | Papel |
|------------|-------|
| OpenTelemetry → X-Ray | Distributed tracing agente/tool/model |
| CloudWatch | Logs e métricas centralizados |

---

## Pipeline CI/CD

```
Developer → git push/PR
    ↓
GitHub Actions (PR validation)
    · lint, unit tests, integration tests
    · Terraform plan
    · ARM64 build
    ↓ (merge to main)
AWS CodePipeline
    1. Build & package runtime (ZIP/container)
    2. Store versioned artifact in S3
    3. Terraform: provision infra (state per env)
    4. Deploy new AgentCore runtime version
    5. Smoke/integration tests on staging
    6. Promote to prod — manual approval
    7. Helm upgrade EKS services
```

---

## Ambientes

| Ambiente | Trigger | Deploy | Aprovação |
|----------|---------|--------|-----------|
| dev | feature branch | automático | não |
| staging | merge to main | automático | não |
| prod | release tag | manual | sim |

### Estratégia Blue/Green

Em staging e prod, o deploy usa Blue/Green:
- **Blue:** versão estável atual
- **Green:** nova versão sendo testada
- **Swap:** quando green passa nos testes, troca para blue

---

## Decisões arquiteturais relevantes

1. **ARM64 desde o início** — builds para Graviton reduzem custo e aumentam performance na AWS.
2. **OIDC em vez de chaves estáticas** — GitHub Actions assume roles AWS via OIDC; zero `AWS_ACCESS_KEY_ID` em secrets.
3. **Endpoint pinning** — nunca usar o endpoint `DEFAULT` do AgentCore; sempre usar endpoints versionados.
4. **State Terraform por ambiente** — cada ambiente tem seu próprio state file no S3, evitando acoplamento.
5. **OpenTelemetry como padrão** — vendor-neutral; exporta para X-Ray hoje, pode migrar para outro backend amanhã.

---

## Referência ao diagrama

O diagrama PlantUML completo está em [`../prompts/solution-diagram-final.puml`](../prompts/solution-diagram-final.puml).

Para renderizar:
```bash
# Com PlantUML instalado
plantuml prompts/solution-diagram-final.puml

# Com Docker
docker run --rm -v $(pwd):/data plantuml/plantuml /data/prompts/solution-diagram-final.puml
```
