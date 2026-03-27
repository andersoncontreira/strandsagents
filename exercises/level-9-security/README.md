# Módulo 9 — Segurança e identidade

**Nível:** Avançado
**Pré-requisito:** Módulo 8 concluído

---

## Objetivo

Implementar segurança em profundidade para agentes: identidade humana (JWT via Cognito), identidade de workload (IAM Role/IRSA), autorização granular e boas práticas de segurança para sistemas agênticos.

---

## Contexto real

> O agente de suporte agora acessa dados sensíveis dos usuários. O time de segurança exige que: (1) apenas usuários autenticados possam invocar o agente, (2) o agente só acesse dados do usuário que fez a requisição, e (3) a identidade do agente seja separada da identidade humana — nunca compartilhando credenciais.

---

## Conceitos abordados

- Identidade humana: JWT, Amazon Cognito, OIDC federation
- Identidade de workload: IAM Role, IRSA, AssumeRole
- Propagação de contexto do usuário do JWT para o agente
- Row-Level Security (RLS) no banco de dados via claims JWT
- Autorização granular: o agente age em nome do usuário, não com poderes administrativos
- Secrets management com AWS Secrets Manager
- Princípio de least privilege aplicado a agentes

---

## Exercícios

### 9.1 — Autenticação com JWT e Cognito

**Objetivo:** Configurar um fluxo de autenticação completo: usuário → Cognito → JWT → agente.

**Passo a passo:**
1. Criar um User Pool no Amazon Cognito (via Terraform)
2. Configurar um App Client para a aplicação
3. Implementar validação de JWT no agente:
   - Verificar assinatura com JWKS do Cognito
   - Validar `issuer`, `audience` e expiração
   - Extrair claims relevantes (`sub`, `email`, `groups`)
4. Testar com token válido e inválido

**Claims JWT relevantes:**
```json
{
  "sub": "user-uuid",
  "email": "user@company.com",
  "cognito:groups": ["support-team"],
  "exp": 1711500000,
  "iss": "https://cognito-idp.us-east-1.amazonaws.com/<user-pool-id>"
}
```

**Resultado esperado:** Agente rejeita requisições sem token válido com HTTP 401.

**Critério de validação:**
```bash
# Sem token
curl -X POST /invoke → 401 Unauthorized

# Com token expirado
curl -H "Authorization: Bearer <expired>" /invoke → 401 Unauthorized

# Com token válido
curl -H "Authorization: Bearer <valid>" /invoke → 200 OK
```

**Desafio extra:** Configure grupos Cognito e implemente autorização baseada em grupo (ex: apenas `admin` pode invocar certas tools).

---

### 9.2 — Identidade do agente vs. identidade do usuário

**Objetivo:** Implementar a separação clara entre o que o agente pode fazer (IAM Role) e o que o usuário pode fazer (JWT claims).

**Passo a passo:**
1. Criar uma IAM Role para o agente com permissões mínimas (apenas recursos necessários)
2. Configurar o agente para propagar o `sub` do usuário (JWT claim) para todas as chamadas downstream
3. Implementar um middleware que injeta o contexto do usuário no agente:
   - `user_id` (do JWT `sub`)
   - `user_groups` (do JWT `cognito:groups`)
4. Garantir que o agente NUNCA usa as credenciais do usuário — apenas as suas próprias (IAM Role)

**Diagrama de identidade:**
```
Usuário → JWT (Cognito) → API Gateway → Agente
                                           |
                               IAM Role (IRSA) → AWS Services
                               + user_id propagado como contexto
```

**Resultado esperado:** Agente executa com sua própria identidade IAM, mas propaga o contexto do usuário para autorização de dados.

**Critério de validação:** Log de cada invocação contém `user_id` do JWT e o ARN da IAM Role do agente — nunca misturados.

**Desafio extra:** Implemente auditoria de cada ação do agente em nome do usuário usando CloudTrail + structured logs.

---

### 9.3 — Row-Level Security via claims JWT

**Objetivo:** Garantir que o agente só acessa dados do usuário autenticado, nunca dados de outros usuários.

**Passo a passo:**
1. Criar uma tabela DynamoDB com `user_id` como chave de partição
2. Criar uma tool `get_user_data` que recebe o `user_id` do contexto JWT (nunca do input do usuário)
3. Implementar validação: o `user_id` da tool sempre vem do JWT, não do input
4. Testar que o agente rejeita tentativas de acessar dados de outros usuários

**Proteção contra prompt injection:**
```python
# ERRADO — user_id vem do input (vulnerável)
def get_user_data(user_id: str) -> dict:
    return dynamo.get_item(user_id=user_id)

# CORRETO — user_id vem do contexto JWT (seguro)
def get_user_data(context: AgentContext) -> dict:
    return dynamo.get_item(user_id=context.jwt_claims["sub"])
```

**Resultado esperado:** Impossível acessar dados de outro usuário via manipulação de input.

**Critério de validação:** Teste de penetração básico — tentativa de acessar `user_id` diferente do JWT é bloqueada.

**Desafio extra:** Adicione proteção contra prompt injection: validate e sanitize qualquer input do usuário antes de passar para o agente.

---

### 9.4 — Secrets Management

**Objetivo:** Gerenciar segredos do agente de forma segura com AWS Secrets Manager.

**Passo a passo:**
1. Migrar todas as credenciais hardcoded para o Secrets Manager
2. Criar uma utility `get_secret(secret_name, env)` para recuperar segredos
3. Implementar cache de segredos com TTL (evitar chamadas excessivas)
4. Configurar rotação automática de segredos via Secrets Manager (onde aplicável)
5. Garantir que segredos NUNCA aparecem em logs (redaction automático)

**Segredos a gerenciar:**
- API keys de serviços externos
- Conexões de banco de dados
- Tokens de serviços de terceiros

**Resultado esperado:** Zero segredos em variáveis de ambiente, arquivos de configuração ou logs.

**Critério de validação:**
```bash
# Scan de segredos no código
trufflesecurity/trufflehog filesystem . --only-verified
# Nenhum segredo encontrado
```

**Desafio extra:** Configure alertas no CloudWatch para detectar padrões de log que pareçam segredos (ex: padrões regex de API keys).

---

## Checklist de segurança — Módulo 9

Ao concluir o módulo, valide todos os itens:

- [ ] JWT validado em cada requisição (assinatura + expiração + audience)
- [ ] Agente usa IAM Role própria (não credenciais do usuário)
- [ ] `user_id` sempre vem do JWT, nunca do input
- [ ] Secrets Manager em uso (zero credenciais em código ou env)
- [ ] Logs não contêm tokens, senhas ou API keys
- [ ] Testes de segurança passam no pipeline CI
- [ ] IRSA configurado com token expiration <= 1h
- [ ] IAM Role com least privilege (nenhuma permissão `*`)

---

## Arquivos esperados ao final do módulo

```
level-9-security/
├── README.md
├── auth/
│   ├── jwt_validator.py
│   └── context.py
├── tools/
│   └── secure_tools.py
├── secrets/
│   └── manager.py
└── docs/
    └── security-checklist.md
```

---

## Referências

- [Amazon Cognito — JWT tokens](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-with-identity-providers.html)
- [AWS Secrets Manager — Best practices](https://docs.aws.amazon.com/secretsmanager/latest/userguide/best-practices.html)
- [OWASP — LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [NIST — Zero Trust Architecture](https://www.nist.gov/publications/zero-trust-architecture)
