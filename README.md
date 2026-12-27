# CoffeLog - Кофейный дневник заваривания V60

Приложение для ведения дневника заваривания кофе методом V60 с отслеживанием вливаний и вкусовых изменений.

## Стек
- Backend: Django 6 + DRF + PostgreSQL
- Frontend: Vue 3 + TypeScript + Pinia
- Инфраструктура: Docker Compose

## Структура проекта

```
coffeLog/
├── backend/              # Django приложение
│   ├── coffeLog/         # проект: settings.py, urls.py, wsgi/asgi
│   ├── common/           # сквозное: health, management-команды
│   ├── beans/            # пачки кофе
│   ├── brews/            # заваривания и вливания
│   ├── grinders/         # кофемолки
│   ├── water/            # вода
│   ├── docs/             # документация БД
│   ├── manage.py
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/             # Vue 3 приложение
├── docker-compose.yml
└── README.md
```

Каждый домен — отдельное Django-приложение верхнего уровня в `backend/`.
API-слой (`api/serializers.py`, `api/views.py`, `api/urls.py`) живёт
внутри своего домена; корневые `coffeLog/urls.py` собирают их под `/api/`.

## Запуск проекта

### Через Docker Compose (рекомендуется):
```bash
docker-compose up --build
```

## API Endpoints

Для каждой сущности таблицы доступны `select` и `insert`:

| Ресурс | Список (`GET`) | По id (`GET`) | Создание (`POST`) |
|---|---|---|---|
| Вливания | `/api/pourings/` | `/api/pourings/<uuid>/` | `/api/pourings/` |
| Пачки кофе | `/api/packs/` | `/api/packs/<uuid>/` | `/api/packs/` |
| Вода | `/api/water/` | `/api/water/<uuid>/` | `/api/water/` |
| Кофемолки | `/api/grinders/` | `/api/grinders/<uuid>/` | `/api/grinders/` |
| Заваривания | `/api/brew-logs/` | `/api/brew-logs/<uuid>/` | `/api/brew-logs/` |

- Списки постраничные: `{count, next, previous, results}`, `page_size`
  от 1 до 100 (по умолчанию 20).
- Ошибки в едином формате: `{"detail": "...", "code": "..."}`
  (+ `fields` при 400).
- `/api/health/` - Проверка живости сервиса

Слои API внутри домена: `api/` → `services.py` / `selectors.py` →
`models.py`, правила — в `domain/rules.py`, ошибки — в `common/errors.py`.
