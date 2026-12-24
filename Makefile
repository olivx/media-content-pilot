UV ?= uv
PNPM ?= corepack pnpm
WEB = cd web/studio && $(PNPM)
COMPOSE = docker compose --env-file .env.local
PY = $(UV) run
SOURCES = apps infrastructure tests

.PHONY: setup settings up down migrate api studio check fix unit integration e2e
setup: settings
	$(UV) sync --locked
	$(WEB) install --frozen-lockfile

settings:
	@test -e .env.local || cp .env.example .env.local

up: settings
	$(COMPOSE) up -d --wait db
	$(MAKE) migrate

down:
	$(COMPOSE) down

migrate:
	$(COMPOSE) run --rm migrate

api: settings
	$(PY) --env-file .env.local uvicorn infrastructure.hosts.api.main:create_app --factory --host 127.0.0.1 --port 8000

studio:
	$(WEB) run dev

check:
	$(PY) ruff format --check $(SOURCES)
	$(PY) ruff check $(SOURCES)
	$(PY) mypy $(SOURCES)
	$(WEB) run typecheck
	$(WEB) run format:check
	python3 -B docs/planning/board.py

fix:
	$(PY) ruff check --fix $(SOURCES)
	$(PY) ruff format $(SOURCES)
	$(WEB) run format

unit:
	$(PY) pytest tests/unit

integration: settings
	UV=$(UV) sh infrastructure/test-integration.sh

e2e:
	$(WEB) run e2e
