# Módulo 5 — CI/CD para agentes

**Nível:** Intermediário
**Pré-requisito:** Módulo 4 concluído; conta GitHub com Actions habilitado

---

## Objetivo

Criar pipelines de CI/CD para agentes: validação automática em PRs e deploy controlado com promoção staging → produção.

---

## Contexto real

> O time precisa garantir que mudanças no agente não quebrem produção. A solução é um pipeline em duas camadas: (1) validação automática a cada PR e (2) deploy controlado com aprovação manual para produção — espelhando o fluxo real de um projeto corporativo.

---

## Conceitos abordados

- Pipeline em duas camadas: CI (validação) e CD (deploy)
- GitHub Actions: workflows, jobs, steps, secrets
- Build e empacotamento do agente (ZIP e container)
- Versionamento de artefatos em S3
- Promoção controlada: staging → prod com aprovação manual
- Estratégia Blue/Green no deploy do agente

---

## Exercícios

### 5.1 — Pipeline de validação (CI)

**Objetivo:** Criar um workflow GitHub Actions que valida cada PR automaticamente.

**Passo a passo:**
1. Criar `.github/workflows/ci.yml`
2. Configurar trigger em `pull_request` para a branch `main`
3. Adicionar os seguintes jobs:
   - `lint`: verificação com `ruff` ou `flake8`
   - `test`: execução da suite de testes com `pytest`
   - `security-scan`: verificação de vulnerabilidades com `bandit` ou `safety`
4. Configurar OIDC para autenticação AWS sem credenciais de longa duração

**Estrutura do workflow:**
```yaml
# .github/workflows/ci.yml
# Jobs: lint → test → security-scan
# Trigger: pull_request → main
# Auth: OIDC (aws-actions/configure-aws-credentials)
```

**Resultado esperado:** Todo PR recebe feedback automático de lint, testes e segurança.

**Critério de validação:** PR com código quebrado falha no pipeline; PR válido passa em todos os checks.

**Desafio extra:** Adicione um job de `terraform plan` para validar mudanças de infraestrutura junto com o código.

---

### 5.2 — Pipeline de deploy (CD)

**Objetivo:** Criar um workflow de deploy acionado após merge na branch `main`.

**Passo a passo:**
1. Criar `.github/workflows/cd.yml`
2. Configurar trigger em `push` para `main` (após CI passar)
3. Implementar os seguintes stages:
   - **Build:** empacotar o agente como ZIP com versão no nome (`agent-v1.2.3.zip`)
   - **Publish:** fazer upload do artefato para S3 com versionamento habilitado
   - **Deploy staging:** acionar deploy no ambiente de staging
   - **Smoke test:** executar testes de fumaça em staging
   - **Approve:** aguardar aprovação manual antes de promover para prod
   - **Deploy prod:** acionar deploy no ambiente de produção

**Resultado esperado:** Merge na `main` dispara o pipeline completo com parada para aprovação antes de prod.

**Critério de validação:**
- Artefato versionado aparece no S3 após o build
- Deploy em staging ocorre automaticamente
- Deploy em prod só ocorre após aprovação explícita

**Desafio extra:** Implemente rollback automático se os smoke tests de staging falharem.

---

### 5.3 — Build de container

**Objetivo:** Empacotar o agente como imagem Docker e publicar no ECR.

**Passo a passo:**
1. Criar `Dockerfile` para o agente (base: `python:3.11-slim`)
2. Otimizar para build ARM64 (target: AWS Graviton)
3. Fazer push para Amazon ECR com tag de versão e tag `latest`
4. Integrar o build de container ao pipeline de CD

**Dockerfile — diretrizes:**
```
# Base: python:3.11-slim
# Build target: linux/arm64
# Usuário não-root
# Variáveis de ambiente configuráveis via ENV
# Health check incluído
```

**Resultado esperado:** Imagem publicada no ECR após cada merge na `main`.

**Critério de validação:**
```bash
docker run --rm agent:latest python -c "import my_agent; print('OK')"
```

**Desafio extra:** Configure multi-stage build para reduzir o tamanho final da imagem.

---

## Arquivos esperados ao final do módulo

```
level-5-cicd/
├── README.md
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── cd.yml
├── Dockerfile
├── .dockerignore
└── scripts/
    ├── build.sh
    ├── smoke_test.sh
    └── rollback.sh
```

---

## Referências

- [GitHub Actions — Documentação](https://docs.github.com/en/actions)
- [aws-actions/configure-aws-credentials (OIDC)](https://github.com/aws-actions/configure-aws-credentials)
- [Amazon ECR — Push de imagens](https://docs.aws.amazon.com/AmazonECR/latest/userguide/docker-push-ecr-image.html)
- [GitHub Environments — Aprovação manual](https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment)
