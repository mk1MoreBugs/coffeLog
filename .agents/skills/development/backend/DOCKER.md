# Модуль: Docker, Compose, окружение

## 1. Сервисы

| Сервис | Образ | Отвечает за |
|---|---|---|
| `db` | `postgres:16-alpine` | данные, healthcheck `pg_isready` |
| `backend` | `backend/Dockerfile` | Django + DRF, миграции при старте (dev) |
| `frontend` | `node:22-alpine` | Vite dev-server, proxy `/api` → `backend:8000` |

- Зависимости — `depends_on` с `condition: service_healthy`.
- Данные — в именованных volume (`pgdata`), не в bind-mount.
- Порт БД наружу — только в dev; в prod не публикуется.
- Пароли — из `.env`; `.env` в `.gitignore`, `.env.example` — в git.
- `package-lock.json` в git: в контейнере ставится `npm ci`.

## 2. Образ backend

- База `python:3.12-slim`, зависимости копируются до исходников.
- Non-root пользователь обязателен.
- `PYTHONUNBUFFERED=1`, `PYTHONDONTWRITEBYTECODE=1`.
- Секретов нет в `ENV` и в слоях образа.
- В dev — bind-mount `./backend:/app` и `runserver`; в prod — собранный
  образ и gunicorn, без `--reload`.
- Миграции в prod — отдельный шаг деплоя, не в `CMD`.

Шаблоны: [Dockerfile](../templates/Dockerfile),
[compose.yaml](../templates/compose.yaml), [Makefile](../templates/Makefile).

## 3. Окружение

- Конфиг — из env, обязательные переменные падают на старте.
- `DJANGO_SETTINGS_MODULE` — `config.settings.dev` в compose,
  `config.settings.test` в тестах, `config.settings.prod` в prod.
- `DATABASE_URL`, `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`,
  `DJANGO_ALLOWED_HOSTS`, `VITE_API_URL`.
- `if settings.DEBUG` в бизнес-логике запрещён: окружение влияет на
  инфраструктуру, не на правила домена.
- Секреты не попадают в логи, трейсы, ответы и коммиты.

## 4. Команды — в Makefile

Единая точка входа, а не команды из чата:

| Команда | Действие |
|---|---|
| `make up` | собрать и поднять `db`, `backend`, `frontend` |
| `make down` | остановить |
| `make migrate` | `manage.py migrate` в backend |
| `make makemigrations` | создать миграции |
| `make test-backend` | `pytest -q` |
| `make lint-backend` | `ruff check`, `ruff format --check`, `mypy` |
| `make test-frontend` | `npm run test:unit -- --run` |
| `make lint-frontend` | `npm run lint`, `npm run type-check` |
| `make check` | все линтеры и тесты |

Правило: новая повторяемая команда добавляется в Makefile с описанием,
а не остаётся в истории чата.

## 5. Чек-лист

- [ ] `make up` поднимает проект с нуля на чистом томе.
- [ ] `make migrate` идемпотентен.
- [ ] `make check` зелёный внутри compose.
- [ ] В git нет `.env`, паролей, `db.sqlite3`.
- [ ] Контейнеры работают не от root.
