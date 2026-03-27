# Infraestrutura — Terraform

Provisionamento da infraestrutura do projeto Strands Agents usando Terraform.

---

## Estrutura

```
terraform/
├── modules/                    # Módulos reutilizáveis
│   ├── agent-runtime/          # Runtime do agente (AgentCore/Lambda)
│   ├── networking/             # VPC, subnets, security groups
│   ├── storage/                # S3, DynamoDB
│   ├── iam/                    # Roles, policies, OIDC
│   └── observability/          # CloudWatch, X-Ray, alertas
│
└── environments/               # Configuração por ambiente
    ├── dev/
    ├── staging/
    └── prod/
```

---

## Pré-requisitos

- Terraform >= 1.6
- AWS CLI configurado com permissões adequadas
- Bucket S3 para state backend (criado manualmente na primeira execução)
- Tabela DynamoDB para state locking (criada manualmente na primeira execução)

---

## Como usar

### Bootstrap (primeira vez)

```bash
# Criar recursos de backend manualmente
aws s3 mb s3://my-terraform-state-$(aws sts get-caller-identity --query Account --output text)
aws dynamodb create-table \
  --table-name terraform-state-lock \
  --attribute-definitions AttributeName=LockID,AttributeType=S \
  --key-schema AttributeName=LockID,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST
```

### Deploy por ambiente

```bash
# Dev
cd environments/dev
terraform init
terraform plan -var-file="terraform.tfvars"
terraform apply -var-file="terraform.tfvars"

# Staging
cd environments/staging
terraform init
terraform plan -var-file="terraform.tfvars"
terraform apply -var-file="terraform.tfvars"

# Prod (requer aprovação manual no pipeline)
cd environments/prod
terraform init
terraform plan -var-file="terraform.tfvars"
terraform apply -var-file="terraform.tfvars"
```

---

## Convenções

- Todos os recursos têm a tag `Environment` com o nome do ambiente
- Resources em prod têm `lifecycle { prevent_destroy = true }`
- Nenhuma credencial de longa duração — autenticação via OIDC no pipeline
- State isolado por ambiente (bucket S3 com chave `<env>/agent/terraform.tfstate`)

---

## Módulos disponíveis

| Módulo | Descrição | Exercício |
|--------|-----------|-----------|
| `iam/` | Roles e policies com least-privilege | Módulo 6.2 |
| `agent-runtime/` | Runtime do agente por ambiente | Módulo 6.3 |
| `networking/` | VPC e configuração de rede | Módulo 6 |
| `storage/` | S3 e DynamoDB | Módulo 6 |
| `observability/` | Alarmes e dashboards | Módulo 8 |
