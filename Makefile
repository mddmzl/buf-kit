PYTHON ?= python3
PROJECT ?=
FORCE ?=
SKILL_DEST ?=

.PHONY: help init install-skill validate

help:
	@echo "BUF kit targets:"
	@echo "  make init PROJECT=/path/to/project [FORCE=1]"
	@echo "  make install-skill [SKILL_DEST=/path/to/skills] [FORCE=1]"
	@echo "  make validate [PROJECT=/path/to/project]"

init:
	@test -n "$(PROJECT)" || (echo "PROJECT is required. Usage: make init PROJECT=/path/to/project" >&2; exit 2)
	@$(PYTHON) scripts/init_project.py --project "$(PROJECT)" $(if $(FORCE),--force)

install-skill:
	@$(PYTHON) scripts/install_skill.py $(if $(SKILL_DEST),--dest "$(SKILL_DEST)") $(if $(FORCE),--force)

validate:
	@$(PYTHON) scripts/validate.py $(if $(PROJECT),--project "$(PROJECT)")
