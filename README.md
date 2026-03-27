# Strands Agents — Training Repository

> **DevOps + AI Agent Academy** — Trilha de capacitação progressiva para uso de Strands Agents em cenários corporativos reais.

---

## Sobre este repositório

Este repositório é uma trilha de treinamento prático (hands-on) para capacitar desenvolvedores no uso do **Strands Agents**, evoluindo desde os fundamentos até cenários próximos de produção com CI/CD, infraestrutura como código e integração com LLMs.

A trilha é inspirada em projetos corporativos reais, com foco em:
- Separação entre runtime, infraestrutura e aplicação
- Pipelines com validação e deploy controlado
- Estratégias Blue/Green, endpoint pinning e rollback seguro
- Autenticação via OIDC e identidade de workloads (IRSA)

---

## Estrutura do projeto

```
.
├── exercises/                  # Módulos de treinamento progressivos
│   ├── level-1-fundamentals/   # Módulo 1 — Fundamentos
│   ├── level-2-use-cases/      # Módulo 2 — Primeiros casos de uso
│   ├── level-3-llm/            # Módulo 3 — Integração com LLMs
│   ├── level-4-structure/      # Módulo 4 — Estrutura de projeto
│   ├── level-5-cicd/           # Módulo 5 — CI/CD para agentes
│   ├── level-6-infra/          # Módulo 6 — Infraestrutura (Terraform)
│   ├── level-7-scale/          # Módulo 7 — Execução em escala
│   ├── level-8-operations/     # Módulo 8 — Operação e confiabilidade
│   └── level-9-security/       # Módulo 9 — Segurança e identidade
│
├── infrastructure/
│   └── terraform/              # IaC — provisionamento por ambiente
│
├── agents/                     # Agentes reutilizáveis de referência
├── docs/                       # Documentação arquitetural e guias
├── examples/                   # Exemplos prontos para referência
└── prompts/                    # Contexto e prompts de projeto
```

---

## Trilha de aprendizado

| Módulo | Nível | Tema |
|--------|-------|------|
| [Level 1](./exercises/level-1-fundamentals/README.md) | Iniciante | Fundamentos do Strands Agents |
| [Level 2](./exercises/level-2-use-cases/README.md) | Iniciante | Primeiros casos de uso |
| [Level 3](./exercises/level-3-llm/README.md) | Intermediário | Integração com LLMs |
| [Level 4](./exercises/level-4-structure/README.md) | Intermediário | Estrutura de projeto |
| [Level 5](./exercises/level-5-cicd/README.md) | Intermediário | CI/CD para agentes |
| [Level 6](./exercises/level-6-infra/README.md) | Avançado | Infraestrutura com Terraform |
| [Level 7](./exercises/level-7-scale/README.md) | Avançado | Execução em escala (EKS) |
| [Level 8](./exercises/level-8-operations/README.md) | Avançado | Operação e confiabilidade |
| [Level 9](./exercises/level-9-security/README.md) | Avançado | Segurança e identidade |

---

## Pré-requisitos gerais

- Python 3.11+
- AWS CLI configurado
- Conta AWS com acesso ao Amazon Bedrock
- Docker
- Terraform >= 1.6
- `strands-agents` SDK instalado

---

## Como usar esta trilha

1. Clone o repositório
2. Siga os módulos em ordem crescente
3. Cada módulo tem seu próprio `README.md` com objetivos, passo a passo e critérios de validação
4. Os desafios extras são opcionais, mas recomendados para consolidar o aprendizado

---

## Contexto arquitetural de referência

A trilha é baseada em uma arquitetura real de produção com AgentCore (AWS). Consulte:
- [`docs/architecture.md`](./docs/architecture.md) — visão geral da arquitetura
- [`prompts/solution-diagram-final.puml`](./prompts/solution-diagram-final.puml) — diagrama PlantUML completo

---

## Autor

Anderson Contreira — [Newstacktrace](https://newstacktrace.com)
