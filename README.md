# CoffeLog - V60 Coffee Brewing Tracker

Кофейный дневник для отслеживания приготовления кофе методом V60.

## 🚀 Быстрый старт через Docker Compose

### Установка и запуск

```bash
# Перейти в проект
cd /home/mk1MoreBugs/projects/coffeLog

# Запустить всё через docker-compose (backend + postgres)
docker-compose up -d --build
```

### Доступ по HTTP API

- Frontend: http://localhost:8080
- Backend API: http://localhost:8000
- PostgreSQL: localhost:5432

## 📦 Структура проекта

```
coffeLog/
├── docs/
│   ├── init_database_0001.sql          # Инициализация БД (SQL)
│   └── database_schema.md               # Детальная схема БД
├── backend/
│   ├── coffeLog/                       # Django приложение
│   │   ├── management/commands/        # MigrateDatabase.py
│   │   └── ...
│   ├── Dockerfile
│   ├── requirements.txt                # Django 6.1.4 + DRF
│   └── docker-compose.yml              # Backend service config
├── frontend/                           # Vue 3 + TypeScript
└── docker-compose.yml                  # Полный стек
```

## 🛠️ Установка локально (опционально)

```bash
# Backend
cd backend
chmod +x setup_backend.sh
./setup_backend.sh  # Устанавливает зависимости из requirements.txt

# База данных через Django
python manage.py initdb --sql-file ../docs/init_database_0001.sql
python manage.py migrate

# Frontend (опционально, через npm)
cd ../frontend
npm install
npm run dev
```

## 📋 Таблицы базы данных

| Таблица | Описание |
|---------|----------|
| `pourings` | Вливания (datetime, pour_number, is_bloom, weight, start/end time) |
| `coffee_packs` | Пачки кофе (name, roast/opening date, descriptors, vendor, processing, act) |
| `water_batches` | Вода (name, date, PPM, act) |
| `grinders` | Кофемолки (name, date, act) |
| `sessions` | Сессии приготовления (datetime, кофейня-вода, вес кофе/воды, помол, температура, вкусы) |
| `session_pourings` | Связь сессия-вливание (session_id, pour_number, act) |

## 🎯 Активность (act)

Определение уровня активности для разных этапов заваривания:

- **G (Green)** - Начальная фаза
- **M (Medium)** - Средняя фаза  
- **F (Full)** - Максимальная фаза

Применяется к: вливаниям, пачкам кофе, воде, кофемолкам.
