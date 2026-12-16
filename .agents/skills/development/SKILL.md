---
name: development
description: >
  Правила кодинга coffeLog: Django 6 + DRF + PostgreSQL, Vue 3 +
  TypeScript + Pinia; слои, API, схема БД, Docker. Загружай перед
  проектированием, написанием или ревью кода.
---

# Разработка (точка входа)

## Правила:
- Скачивай и запускай python пакеты только в .venv откружении (./backend/.venv/)
- Запускай проект только через Docker Compose
- Никогда не создавай папки bin, include, lib, libs, venv внутри Django-приложения.
- Все промежуточные файлы и скрипты складывай только в .tmp/ в корне проекта.
- Перед созданием любого файла или папки проверь, не противоречит ли это структуре Django-проекта.

## Стек (решено, не меняем без причины)

| Часть | Выбор |
|---|---|
| Backend | Python 3.14, Django 6.x.x, DRF, psycopg 3 |
| БД | PostgreSQL 19-alpine |
| Frontend | Vue 3, `<script setup>`, TypeScript strict, Pinia, Vue Router, Vite |
| Тесты | pytest + pytest-django; Vitest + Vue Test Utils |
| Запуск | Docker Compose (`db`, `backend`, `frontend`), Makefile; ruff, mypy, ESLint |

## Как пользоваться

1. Этот файл держит инварианты и карту. Читай только нужные модули.
2. При конфликте: 1) этот файл, 2) `shared/`, 3) профильный модуль,
   4) стиль соседнего кода, 5) привычки языка.
3. Работаешь локальной моделью — сначала
   [LOCAL_MODEL.md](shared/LOCAL_MODEL.md).
4. Любая правка кода — по [WORKFLOW.md](shared/WORKFLOW.md):
   ветка → тест → код → линтер → тесты → коммит.

## Карта модулей

### Общее

| Модуль | Когда читать |
|---|---|
| [shared/WORKFLOW.md](shared/WORKFLOW.md) | ветки, TDD, коммит, definition of done |
| [shared/LOCAL_MODEL.md](shared/LOCAL_MODEL.md) | правила работы Qwen 3.5 4B |
| [shared/ARCHITECTURE.md](shared/ARCHITECTURE.md) | слои, границы, структура проекта |
| [shared/CLEAN_CODE.md](shared/CLEAN_CODE.md) | SRP, KISS, DRY, размеры, имена |

### Backend

| Модуль | Когда читать |
|---|---|
| [backend/DJANGO.md](backend/DJANGO.md) | приложения, вьюхи, сериализаторы, сервисы, ошибки |
| [backend/DATABASE.md](backend/DATABASE.md) | модели, миграции, транзакции, запросы |
| [backend/DOCKER.md](backend/DOCKER.md) | образ, compose, окружение, Makefile |

### Frontend

| Модуль | Когда читать |
|---|---|
| [frontend/VUE.md](frontend/VUE.md) | компоненты, реактивность, композаблы |
| [frontend/TYPESCRIPT.md](frontend/TYPESCRIPT.md) | strict, типы DTO, union |
| [frontend/PINIA.md](frontend/PINIA.md) | стор на домен, `storeToRefs` |
| [frontend/API_LAYER.md](frontend/API_LAYER.md) | http-клиент, api-модули, ошибки |

## Инварианты (нарушать нельзя)

1. Монолит: один репозиторий, один compose; frontend ходит только в
   HTTP API, в БД не лезет.
2. Один домен = одно Django-приложение = один модуль фронтенда.
3. Зависимости внутрь: `api → services/selectors → models`; `domain`
   не импортирует Django.
4. Вьюха тонкая; ORM — только в `selectors.py` и `services.py`.
5. Одна транзакция на use-case; побочные эффекты — после коммита.
6. Границу слоя пересекает тип, а не `dict`/`any`.
7. Доменные ошибки типизированы; HTTP-статус задаёт граница API.
8. Секреты — только из окружения; `async` — только для внешнего I/O.
9. KISS/YAGNI; DRY — после третьего реального дубля; одна причина
   изменения у функции/класса/компонента.
10. Нет мёртвого кода, `print`/`console.log`, магических чисел.
11. Функция ≤ 20 строк (сигнал — 40), файл ≤ 150 (сигнал — 300),
    компонент ≤ 150 (сигнал — 250).
12. Правка не закончена, пока линтер, типы и тесты не зелёные.

## Перед кодом

1. Зафиксируй задачу: вход, выход, «готово, когда», что не входит.
2. Определи домен и слой, который меняется.
3. Прочитай 1–2 нужных модуля, не все.
4. Найди ближайший существующий код того же слоя и повтори паттерн.
5. Напиши падающий тест на сценарий — до кода.

## После кода

| Изменено | Обязательные команды |
|---|---|
| backend | `make lint-backend`, `make test-backend` |
| frontend | `make lint-frontend`, `make test-frontend` |
| оба | `make check` |
| миграция | `make migrate` на чистой БД + тесты |

Требования:

- 0 ошибок; предупреждения — только те, что были до правки.
- Подавления (`# noqa`, `@ts-ignore`, `eslint-disable`) — только с
  причиной в комментарии.
- Итог прогонов (команды и результат) прикладывай в ответ.
