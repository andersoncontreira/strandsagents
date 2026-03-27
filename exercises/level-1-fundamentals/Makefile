# ─────────────────────────────────────────────────────────────
#  Level 1 — Fundamentos do Strands Agents
#  Makefile com targets: setup, clean, validate
# ─────────────────────────────────────────────────────────────

# Caminho do venv (raiz do repo — dois níveis acima)
REPO_ROOT  := ../..
VENV_SCRIPT := $(REPO_ROOT)/scripts/python/venv.sh
VENV_DIR   := $(REPO_ROOT)/venv
PYTHON     := $(VENV_DIR)/bin/python
PIP        := $(VENV_DIR)/bin/pip

.DEFAULT_GOAL := help

.PHONY: help setup clean validate

help:  ## Mostra os targets disponíveis
	@grep -E '^[a-zA-Z_-]+:.*##' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*##"}; {printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

setup:  ## Cria o venv e instala as dependências do exercício
	@echo ">>> Criando venv via script compartilhado..."
	@cd $(REPO_ROOT) && bash scripts/python/venv.sh
	@echo ">>> Instalando dependências do level-1..."
	@$(PIP) install -r requirements.txt
	@echo ">>> Setup concluído. Ative o venv com:"
	@echo "    source $(VENV_DIR)/bin/activate"

clean:  ## Remove o venv
	@echo ">>> Removendo venv..."
	@rm -rf $(VENV_DIR)
	@echo ">>> Venv removido."

validate:  ## Valida instalação: import strands + credenciais AWS
	@echo ">>> Validando instalação do strands-agents..."
	@$(PYTHON) -c "import strands; print('strands-agents OK — versão:', strands.__version__)"
	@echo ">>> Validando credenciais AWS..."
	@aws sts get-caller-identity
