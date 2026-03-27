# Módulo 6 — Infraestrutura com Terraform

**Nível:** Avançado
**Pré-requisito:** Módulo 5 concluído; Terraform >= 1.6 instalado; permissões AWS para criar recursos

---

## Objetivo

Provisionar a infraestrutura necessária para o agente usando Terraform, com separação por ambiente e autenticação via OIDC — sem credenciais de longa duração.

---

## Contexto real

> O time de plataforma precisa que a infraestrutura do agente seja reproduzível e auditável. O uso de Terraform garante que qualquer desenvolvedor possa recriar o ambiente exato, e a autenticação via OIDC elimina o risco de vazamento de credenciais AWS em pipelines CI/CD.

---

## Conceitos abordados

- Estrutura modular de Terraform para múltiplos ambientes
- State management com S3 backend + DynamoDB lock
- OIDC para autenticação GitHub Actions → AWS sem chaves estáticas
- Módulos reutilizáveis para recursos do agente
- Separação de estado por ambiente (dev/staging/prod)
- Outputs e referências entre módulos

---

## Estrutura do Terraform

```
infrastructure/terraform/
├── modules/
│   ├── agent-runtime/      # Módulo do runtime do agente (AgentCore)
│   ├── networking/         # VPC, subnets, security groups
│   ├── storage/            # S3, DynamoDB
│   ├── iam/                # Roles e policies
│   └── observability/      # CloudWatch, X-Ray
│
└── environments/
    ├── dev/
    │   ├── main.tf
    │   ├── variables.tf
    │   ├── outputs.tf
    │   └── terraform.tfvars
    ├── staging/
    │   └── ...
    └── prod/
        └── ...
```

---

## Exercícios

### 6.1 — Backend e state management

**Objetivo:** Configurar o Terraform backend remoto com S3 e DynamoDB para state locking.

**Passo a passo:**
1. Criar bucket S3 para state com versionamento habilitado
2. Criar tabela DynamoDB para state locking
3. Configurar `backend.tf` em cada ambiente
4. Executar `terraform init` e validar conectividade com o backend

**Configuração esperada:**
```hcl
# backend.tf
terraform {
  backend "s3" {
    bucket         = "my-terraform-state-<account-id>"
    key            = "<env>/agent/terraform.tfstate"
    region         = "us-east-1"
    dynamodb_table = "terraform-state-lock"
    encrypt        = true
  }
}
```

**Resultado esperado:** `terraform init` conecta ao backend remoto sem erros.

**Critério de validação:** State file aparece no S3 após o primeiro `terraform apply`.

**Desafio extra:** Adicione uma política de bucket que impede deleção acidental do state file.

---

### 6.2 — Módulo IAM e OIDC

**Objetivo:** Criar roles e policies com least-privilege para o agente e configurar OIDC para GitHub Actions.

**Passo a passo:**
1. Criar um módulo `iam/` com:
   - IAM Role para execução do agente (execution role)
   - IAM Role para GitHub Actions via OIDC (CI/CD role)
   - Policies com permissões mínimas necessárias
2. Configurar o OIDC provider para `token.actions.githubusercontent.com`
3. Restringir a assume role por repositório e branch (ex: apenas `main`)
4. Validar que o GitHub Actions consegue assumir a role via OIDC

**Resultado esperado:** Pipeline CI/CD autentica na AWS via OIDC sem chaves estáticas.

**Critério de validação:**
```bash
# No pipeline CI/CD — sem AWS_ACCESS_KEY_ID configurado
aws sts get-caller-identity
# Retorna a role OIDC assumida
```

**Desafio extra:** Crie uma política de SCP (Service Control Policy) que impede criação de credenciais de longa duração.

---

### 6.3 — Módulo do runtime do agente

**Objetivo:** Provisionar os recursos necessários para executar o agente (AgentCore ou Lambda).

**Passo a passo:**
1. Criar o módulo `agent-runtime/` com:
   - Recurso de deploy do agente (AgentCore / Lambda)
   - Configuração de variáveis de ambiente por ambiente
   - Endpoint pinning (nunca usar endpoint `DEFAULT`)
   - Configuração de timeout e memória
2. Criar variáveis para parametrizar por ambiente
3. Criar outputs para o endpoint e ARN do agente

**Parâmetros por ambiente:**
| Parâmetro | dev | staging | prod |
|-----------|-----|---------|------|
| memory_mb | 512 | 1024 | 2048 |
| timeout_s | 30 | 60 | 120 |
| min_instances | 0 | 1 | 2 |

**Resultado esperado:** `terraform apply` em cada ambiente cria o runtime com configurações específicas.

**Critério de validação:** Output `agent_endpoint` disponível após apply; endpoint funciona para chamadas de teste.

**Desafio extra:** Adicione `lifecycle { prevent_destroy = true }` no ambiente de produção.

---

### 6.4 — Deploy multi-ambiente

**Objetivo:** Executar deploy nas três camadas (dev → staging → prod) de forma controlada.

**Passo a passo:**
1. Executar `terraform apply` em dev com variáveis de dev
2. Validar funcionamento em dev
3. Promover para staging com `terraform apply` em staging
4. Executar smoke tests em staging
5. Aprovar e promover para prod

**Fluxo de promoção:**
```
terraform apply (dev)
    ↓ [validação manual]
terraform apply (staging)
    ↓ [smoke tests automáticos]
    ↓ [aprovação manual]
terraform apply (prod)
```

**Resultado esperado:** Três ambientes provisionados com configurações isoladas.

**Critério de validação:** `terraform show` em cada ambiente confirma recursos específicos do ambiente.

**Desafio extra:** Configure workspaces Terraform como alternativa à estrutura de diretórios por ambiente.

---

## Arquivos esperados ao final do módulo

```
infrastructure/terraform/
├── modules/
│   ├── agent-runtime/
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   └── outputs.tf
│   └── iam/
│       ├── main.tf
│       ├── variables.tf
│       └── outputs.tf
└── environments/
    ├── dev/
    ├── staging/
    └── prod/
```

---

## Referências

- [Terraform — S3 Backend](https://developer.hashicorp.com/terraform/language/settings/backends/s3)
- [GitHub Actions OIDC com AWS](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services)
- [AWS IAM — Least privilege](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
