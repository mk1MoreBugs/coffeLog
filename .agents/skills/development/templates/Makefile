COMPOSE = docker compose

.PHONY: up down migrate makemigrations test test-backend test-frontend \
        lint-backend lint-frontend check

up:
	$(COMPOSE) up -d --build

down:
	$(COMPOSE) down

migrate:
	$(COMPOSE) exec -T backend python manage.py migrate

makemigrations:
	$(COMPOSE) exec -T backend python manage.py makemigrations

test-backend:
	$(COMPOSE) exec -T backend pytest -q

lint-backend:
	$(COMPOSE) exec -T backend sh -c "ruff check . && ruff format --check . && mypy ."

test-frontend:
	$(COMPOSE) exec -T frontend npm run test:unit -- --run

lint-frontend:
	$(COMPOSE) exec -T frontend npm run lint
	$(COMPOSE) exec -T frontend npm run type-check

test: test-backend test-frontend

check: lint-backend lint-frontend test
