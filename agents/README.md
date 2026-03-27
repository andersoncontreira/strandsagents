# Agents — Agentes de referência

Este diretório contém agentes reutilizáveis construídos ao longo da trilha de treinamento e disponibilizados como referência para projetos reais.

---

## Agentes disponíveis

| Agente | Descrição | Módulo de origem |
|--------|-----------|-----------------|
| `hello-agent/` | Agente básico de demonstração | Módulo 1 |
| `support-agent/` | Agente de suporte técnico com tools | Módulo 2-3 |
| `structured-agent/` | Agente com input/output tipado | Módulo 2 |
| `bedrock-agent/` | Agente integrado ao Amazon Bedrock | Módulo 3 |

---

## Como usar um agente de referência

```bash
cd agents/support-agent
pip install -r requirements.txt
cp .env.example .env  # configure as variáveis necessárias
python -m agent
```

---

## Estrutura padrão de cada agente

```
<agent-name>/
├── agent/
│   ├── __init__.py
│   ├── core.py
│   └── tools/
├── config/
│   └── settings.py
├── tests/
├── requirements.txt
├── .env.example
└── README.md
```

> Os agentes são criados gradualmente conforme os módulos do treinamento são concluídos.
