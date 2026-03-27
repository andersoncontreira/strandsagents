# Módulo 4 — Estrutura de projeto

**Nível:** Intermediário
**Pré-requisito:** Módulo 3 concluído

---

## Objetivo

Organizar o código de um agente seguindo boas práticas de engenharia de software: separação de responsabilidades, configuração por ambiente, versionamento e testabilidade.

---

## Contexto real

> O agente de suporte criado nos módulos anteriores precisa ser entregue para outros times. Para isso, o código precisa estar bem organizado, com separação clara entre lógica do agente, infraestrutura e configuração, além de ser testável e versionável.

---

## Conceitos abordados

- Separação entre agent logic, infra e configuração
- Configuração por ambiente (dev, staging, prod) via variáveis de ambiente
- Estrutura de pacotes Python para projetos de agentes
- Testes unitários de tools e fluxos de agente
- Versionamento semântico (SemVer) aplicado a agentes

---

## Exercícios

### 4.1 — Reorganização do código

**Objetivo:** Refatorar o código dos módulos anteriores em uma estrutura de projeto profissional.

**Estrutura alvo:**
```
my_agent/
├── agent/
│   ├── __init__.py
│   ├── core.py          # instanciação e configuração do agente
│   ├── tools/
│   │   ├── __init__.py
│   │   └── api_tool.py
│   └── prompts/
│       └── system.py
├── config/
│   ├── __init__.py
│   ├── settings.py      # configurações centralizadas
│   └── environments/
│       ├── dev.env
│       ├── staging.env
│       └── prod.env
├── tests/
│   ├── test_tools.py
│   └── test_agent.py
├── requirements.txt
├── requirements-dev.txt
└── Makefile
```

**Passo a passo:**
1. Criar a estrutura de pacotes acima
2. Migrar o código dos módulos anteriores para os locais corretos
3. Centralizar toda configuração em `settings.py`
4. Garantir que o agente ainda funciona após a refatoração

**Resultado esperado:** Projeto executável com `python -m my_agent` usando a estrutura proposta.

**Critério de validação:** `python -m pytest tests/` passa sem erros.

**Desafio extra:** Adicione um `pyproject.toml` e configure o projeto como um pacote Python instalável.

---

### 4.2 — Configuração por ambiente

**Objetivo:** Criar um sistema de configuração que adapta o comportamento do agente por ambiente.

**Passo a passo:**
1. Criar arquivos `.env` para dev, staging e prod com valores diferentes
2. Criar um `settings.py` que carrega o ambiente correto baseado em `APP_ENV`
3. Validar configurações obrigatórias na inicialização (fail-fast)
4. Garantir que segredos nunca aparecem em logs

**Configurações por ambiente:**
| Parâmetro | dev | staging | prod |
|-----------|-----|---------|------|
| log_level | DEBUG | INFO | WARNING |
| model_id | haiku | sonnet | sonnet |
| max_tokens | 512 | 1024 | 2048 |
| timeout_seconds | 30 | 60 | 120 |

**Resultado esperado:** `APP_ENV=staging python -m my_agent` usa configurações de staging automaticamente.

**Critério de validação:** Log de inicialização confirma o ambiente e parâmetros carregados.

**Desafio extra:** Adicione validação de schema de configuração com Pydantic Settings.

---

### 4.3 — Testes do agente

**Objetivo:** Escrever testes unitários para tools e testes de integração para o fluxo do agente.

**Passo a passo:**
1. Configurar `pytest` com fixtures básicas
2. Criar testes unitários para cada tool (mockar chamadas externas)
3. Criar um teste de integração que executa o agente completo
4. Configurar cobertura mínima de 70% com `pytest-cov`

**Resultado esperado:** Suite de testes executável com `make test`.

**Critério de validação:**
```bash
make test
# Todos os testes passam
# Coverage >= 70%
```

**Desafio extra:** Adicione testes parametrizados para validar o comportamento do agente com diferentes inputs.

---

### 4.4 — Versionamento

**Objetivo:** Aplicar versionamento semântico ao agente e criar um processo de release controlado.

**Passo a passo:**
1. Definir a versão atual em `agent/__init__.py` (ex: `__version__ = "1.0.0"`)
2. Criar um `CHANGELOG.md` com o formato Keep a Changelog
3. Definir regras de versionamento: quando bumpar major, minor e patch
4. Criar um script `scripts/bump_version.sh` para automatizar o bump

**Resultado esperado:** Agente expõe sua versão via `python -c "import my_agent; print(my_agent.__version__)"`.

**Critério de validação:** `CHANGELOG.md` existe e está atualizado com a versão atual.

**Desafio extra:** Configure `commitizen` para gerar CHANGELOGs automaticamente a partir de commits convencionais.

---

## Arquivos esperados ao final do módulo

```
level-4-structure/
├── README.md
├── my_agent/               # pacote Python do agente
├── tests/
├── scripts/
├── pyproject.toml
└── Makefile
```

---

## Referências

- [Pydantic Settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)
- [pytest — Documentação](https://docs.pytest.org/)
- [Keep a Changelog](https://keepachangelog.com/)
- [Semantic Versioning](https://semver.org/)
