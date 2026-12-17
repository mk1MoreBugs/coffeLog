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
│   ├── coffeLog/        # Основное приложение Django
│   │   ├── api/         # ViewSet для DRF API
│   │   ├── models/      # Django модели
│   │   └── management/  # Управление (команды)
│   ├── config/          # Настройки Django
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/            # Vue 3 приложение
├── docs/               # Документация БД
├── backend/
├── docker-compose.yml
└── README.md
```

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
- `/api/sessions/` - Сессии (CRUD)
- `/api/session-pourings/` - Связи сессия-вливание (CRUD)
