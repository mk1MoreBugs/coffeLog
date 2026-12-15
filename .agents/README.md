# .agents — навыки проекта coffeLog

Правила для AI-агентов и людей. Навык = `SKILL.md` (точка входа) +
модули, которые подгружаются по необходимости.

## Стек

Монолит в одном репозитории: Django 5.2 + DRF + PostgreSQL 16,
Vue 3 + TypeScript + Pinia + Vite, Docker Compose.

Фронтенд — Vue, а не React: однофайловые компоненты держат шаблон,
логику и стили в одной единице, router и стор официальные, выбор
библиотек не тратит контекст. Для локальной модели меньше сущностей —
меньше ошибок.

## Навыки

| Навык | Когда загружать |
|---|---|
| [development](skills/development/SKILL.md) | проектирование, код, API, схема БД |
| [refactoring](skills/refactoring/SKILL.md) | изменение структуры без изменения поведения |
| [testing](skills/testing/SKILL.md) | тесты, TDD, проверка сценариев |

## Рабочий цикл (кратко)

1. Крупная фича → отдельная ветка `feature/<slug>` от `dev`. Мелкая
   правка → текущая ветка. Ветка на каждое изменение не создаётся.
2. TDD: падающий тест → минимальный код → линтер → все тесты зелёные.
3. Коммит только после зелёных проверок, формат — Conventional Commits.

Детали: [WORKFLOW](skills/development/shared/WORKFLOW.md). Протокол для
локальной Qwen 3.5 4B: [LOCAL_MODEL](skills/development/shared/LOCAL_MODEL.md).

## Структура

```
.agents/
└── skills/
    ├── development/
    │   ├── SKILL.md              # инварианты, карта модулей
    │   ├── shared/               # WORKFLOW, LOCAL_MODEL, ARCHITECTURE, CLEAN_CODE
    │   ├── backend/              # DJANGO, DATABASE, DOCKER
    │   ├── frontend/             # VUE, TYPESCRIPT, PINIA, API_LAYER
    │   └── templates/            # Dockerfile, compose.yaml, Makefile
    ├── refactoring/
    │   ├── SKILL.md              # когда и как рефакторить
    │   └── SMELLS.md             # запахи и ходы
    └── testing/
        ├── SKILL.md              # стратегия и TDD-цикл
        ├── BACKEND.md            # pytest + pytest-django
        └── FRONTEND.md           # Vitest + Vue Test Utils
```

`skills/` — обязательный уровень: goose ищет `SKILL.md` только в
`.agents/skills/<имя>/`.

## Правила поддержки

- **Правило живёт в одном месте.** Вместо копии — ссылка. Дубли
  расходуют контекст на каждой задаче.
- **Точка входа ≤ 100 строк**: инварианты, карта модулей, скоуп.
- **Модуль ≤ 120 строк**, одна тема.
- Ссылки между файлами — относительные и проверяемые.
- Правила держим в соответствии с кодом: после первых решений по стеку
  модули ревизуются, неприменимое удаляется.
- Меняешь правило — обнови карту модулей точки входа.
