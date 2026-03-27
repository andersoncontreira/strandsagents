# Módulo 7 — Execução em escala

**Nível:** Avançado
**Pré-requisito:** Módulo 6 concluído; acesso a um cluster EKS (ou simulação local com kind/minikube)

---

## Objetivo

Executar agentes como workloads distribuídos em containers, integrando com Amazon EKS para cenários de maior escala e resiliência.

---

## Contexto real

> O agente de suporte ganhou adoção e precisa lidar com dezenas de requisições simultâneas. O time decide containerizar o agente e orquestrá-lo no EKS, separando o runtime gerenciado (AgentCore) das camadas de orquestração (BFF/workers no EKS).

---

## Conceitos abordados

- Containerização de agentes com Docker
- Kubernetes básico: Deployment, Service, ConfigMap, Secret
- IRSA (IAM Roles for Service Accounts) — autenticação AWS por pod
- Helm charts para empacotamento e deploy de agentes
- Separação entre runtime gerenciado (AgentCore) e workloads auxiliares (EKS)
- Horizontal Pod Autoscaler (HPA) básico

---

## Exercícios

### 7.1 — Containerização do agente

**Objetivo:** Preparar o agente para execução em ambiente Kubernetes.

**Passo a passo:**
1. Revisar o `Dockerfile` do módulo 5 para adequação ao EKS
2. Configurar o agente para ler toda configuração de variáveis de ambiente (12-factor app)
3. Implementar health check endpoint (`/healthz` e `/readyz`)
4. Testar o container localmente com `docker run` simulando as variáveis de ambiente do EKS

**Checklist de prontidão para Kubernetes:**
- [ ] Processo roda como usuário não-root
- [ ] Configuração via variáveis de ambiente (sem arquivos config hardcoded)
- [ ] Health check HTTP implementado
- [ ] Sinal SIGTERM tratado graciosamente (graceful shutdown)
- [ ] Build para ARM64 (Graviton)

**Resultado esperado:** Container executável que passa em todos os itens do checklist.

**Desafio extra:** Adicione um endpoint `/metrics` com métricas Prometheus básicas (requests_total, latency_seconds).

---

### 7.2 — Deploy no EKS com Helm

**Objetivo:** Criar um Helm chart para o agente e fazer deploy em um namespace dedicado.

**Passo a passo:**
1. Criar um Helm chart básico com `helm create agent-chart`
2. Configurar os seguintes recursos no chart:
   - `Deployment` com réplicas configuráveis
   - `Service` (ClusterIP)
   - `ConfigMap` para configurações não sensíveis
   - `ServiceAccount` com anotação IRSA
3. Criar `values-dev.yaml`, `values-staging.yaml` e `values-prod.yaml`
4. Fazer deploy no cluster com `helm upgrade --install`

**Estrutura do chart:**
```
agent-chart/
├── Chart.yaml
├── values.yaml          # valores default
├── values-dev.yaml
├── values-staging.yaml
├── values-prod.yaml
└── templates/
    ├── deployment.yaml
    ├── service.yaml
    ├── configmap.yaml
    ├── serviceaccount.yaml
    └── hpa.yaml
```

**Resultado esperado:** `helm status agent-chart` mostra `deployed` no namespace correto.

**Critério de validação:**
```bash
kubectl get pods -n agent-system
# Pods em Running
kubectl logs -n agent-system deployment/agent -f
# Logs de inicialização sem erros
```

**Desafio extra:** Adicione um `NetworkPolicy` que restringe o tráfego de entrada apenas ao namespace do BFF.

---

### 7.3 — IRSA — autenticação AWS por pod

**Objetivo:** Configurar IRSA para que o pod do agente assuma uma IAM Role sem credenciais hardcoded.

**Passo a passo:**
1. Criar uma IAM Role com trust policy para o OIDC provider do cluster EKS
2. Criar um `ServiceAccount` no Kubernetes com a anotação `eks.amazonaws.com/role-arn`
3. Associar o ServiceAccount ao Deployment do agente
4. Validar que o pod consegue chamar a AWS (ex: `aws sts get-caller-identity`)

**Configuração IRSA esperada:**
```yaml
# ServiceAccount
annotations:
  eks.amazonaws.com/role-arn: arn:aws:iam::<account>:role/agent-execution-role
```

**Resultado esperado:** Pod assume a IAM Role automaticamente via token projetado pelo EKS.

**Critério de validação:**
```bash
kubectl exec -n agent-system deployment/agent -- \
  aws sts get-caller-identity
# Retorna a role IRSA
```

**Desafio extra:** Configure token expiration para 1 hora (padrão é 24h) como boa prática de segurança.

---

### 7.4 — Autoscaling básico

**Objetivo:** Configurar escalonamento automático do agente baseado em CPU/memória.

**Passo a passo:**
1. Definir `requests` e `limits` de CPU e memória no Deployment
2. Criar um `HorizontalPodAutoscaler` com:
   - `minReplicas: 1`
   - `maxReplicas: 5`
   - `targetCPUUtilizationPercentage: 70`
3. Simular carga e validar que o HPA escala os pods
4. Validar scale-down após redução de carga

**Resultado esperado:** Número de réplicas aumenta automaticamente sob carga.

**Critério de validação:**
```bash
kubectl get hpa -n agent-system -w
# REPLICAS aumenta sob carga e reduz quando carga diminui
```

**Desafio extra:** Configure escalonamento baseado em métrica customizada (ex: tamanho da fila de requests).

---

## Arquivos esperados ao final do módulo

```
level-7-scale/
├── README.md
├── Dockerfile
├── k8s/
│   └── agent-chart/
│       ├── Chart.yaml
│       ├── values.yaml
│       ├── values-dev.yaml
│       ├── values-staging.yaml
│       ├── values-prod.yaml
│       └── templates/
└── scripts/
    ├── deploy.sh
    └── load_test.sh
```

---

## Referências

- [Amazon EKS — IRSA](https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.html)
- [Helm — Documentação](https://helm.sh/docs/)
- [Kubernetes — HPA](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/)
- [12-Factor App](https://12factor.net/)
