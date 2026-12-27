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

- `/api/pourings/` - Вливания (CRUD)
- `/api/packs/` - Пачки кофе (CRUD)
- `/api/water/` - Вода (CRUD)
- `/api/grinders/` - Кофемолки (CRUD)
- `/api/brew-logs/` - Заваривания (CRUD)
- `/api/health/` - Проверка живости сервиса
