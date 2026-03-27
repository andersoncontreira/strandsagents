# Módulo 1 — Fundamentos do Strands Agents

**Nível:** Iniciante
**Pré-requisito:** Python 3.11+, AWS CLI configurado

---

## Objetivo

Compreender o que é o Strands Agents, instalar o SDK, configurar o ambiente e executar o primeiro agente funcional.

---

## Contexto real

> Uma empresa precisa avaliar o Strands Agents como plataforma para construir assistentes internos. O primeiro passo é garantir que a equipe consegue instalar, configurar e executar um agente básico localmente antes de evoluir para ambientes cloud.

---

## Conceitos abordados

- O que é o Strands Agents e seu posicionamento no ecossistema de Agentic AI
- Diferença entre agente, ferramenta (tool) e modelo (LLM)
- Ciclo de execução de um agente: input → raciocínio → ação → output
- Configuração do ambiente Python e variáveis de ambiente AWS

---

## Exercícios

### 1.1 — Instalação

**Objetivo:** Instalar o `strands-agents` SDK e validar o ambiente.

**Passo a passo:**
1. Criar um virtualenv Python dedicado
2. Instalar o SDK via `pip`
3. Validar a instalação com um import básico
4. Configurar credenciais AWS (via `aws configure` ou variáveis de ambiente)

**Resultado esperado:** SDK instalado sem erros; credenciais AWS válidas.

**Critério de validação:**
```bash
python -c "import strands; print(strands.__version__)"
aws sts get-caller-identity
```

**Desafio extra:** Automatize a criação do ambiente com um `Makefile` com os targets `setup` e `clean`.

```
cd exercises/level-1-fundamentals
  make          # mostra os targets disponíveis (help é o default)                                                                                                                                                                                                                                                 
  make setup    # cria o venv + instala strands-agents e python-dotenv                                                                                                                                                                                                                                             
  make validate # verifica se o SDK foi instalado e se as credenciais AWS estão OK                                                                                                                                                                                                                                 
  make clean    # remove o venv quando quiser recomeçar                                                                                                                                                                                                                                                            
```                                                                                                                                                                                                                                                                                                                   
Decisões do Makefile:                                                                                                                                                                                                                                                                                            
                                                                                                                                                                                                                                                                                                                 
- VENV_DIR na raiz do repo — seguiu o que você já fez; o venv não fica dentro do exercício e pode ser reutilizado nos outros módulos.                                                                                                                                                                            
- VENV_SCRIPT — reutiliza o scripts/python/venv.sh que você criou, sem duplicar lógica.                                                                                                                                                                                                                        
- PYTHON e PIP com caminho absoluto — funciona sem precisar ativar o venv manualmente antes de rodar o make.                                                                                                                                                                                                     
- validate — vai além do exercício básico e já executa os critérios de validação do README.     

---

### 1.2 — Configuração básica

**Objetivo:** Entender as opções de configuração do agente (modelo, região, parâmetros).

**Passo a passo:**
1. Criar um arquivo `agent_config.py` com configuração básica
2. Definir o modelo a ser usado (ex: `anthropic.claude-3-5-sonnet-20241022-v2:0` via Bedrock)
3. Definir região AWS e timeout
4. Validar que a configuração é carregada corretamente

**Resultado esperado:** Objeto de configuração instanciado sem erros.

**Critério de validação:** Script Python executa sem exceções e imprime a configuração carregada.

**Desafio extra:** Mova as configurações sensíveis para um arquivo `.env` e use `python-dotenv` para carregá-las.

---

### 1.3 — Primeiro agente

**Objetivo:** Criar e executar um agente simples que responde a uma pergunta.

**Passo a passo:**
1. Criar o arquivo `hello_agent.py`
2. Instanciar o agente com a configuração do exercício 1.2
3. Enviar uma mensagem simples ao agente
4. Imprimir a resposta no terminal

**Resultado esperado:** O agente responde de forma coerente à mensagem enviada.

**Critério de validação:**
```bash
python hello_agent.py
# Esperado: resposta do agente impressa no terminal
```

**Desafio extra:** Adicione um loop para o agente aceitar múltiplas perguntas em sequência (REPL simples).

---

## Arquivos esperados ao final do módulo

```
level-1-fundamentals/
├── README.md
├── requirements.txt
├── .env.example
├── Makefile
├── agent_config.py
└── hello_agent.py
```

---

## Referências

- [Strands Agents — Documentação oficial](https://strandsagents.io/docs)
- [Amazon Bedrock — Modelos disponíveis](https://docs.aws.amazon.com/bedrock/latest/userguide/models-supported.html)
- [AWS CLI — Configuração de credenciais](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-quickstart.html)
