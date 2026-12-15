# Модуль: PostgreSQL и Django ORM

Слой данных. Транзакции и слои — `shared/ARCHITECTURE.md`.

## 1. Модели

- PK — `BigAutoField` по умолчанию (KISS). UUID — только если ID
  публичный и последовательность нельзя раскрывать.
- Имена: таблицы во множественном числе (`brews`, `beans`), поля —
  `snake_case`, FK — `<entity>_id` (`bean` → колонка `bean_id`).
- Время — `DateTimeField` с `USE_TZ=True` (UTC). Никаких naive datetime.
- Деньги — `DecimalField`, не `float`.
- `created_at` — `auto_now_add`; `updated_at` — `auto_now`.
- FK — `on_delete=PROTECT` для значимых связей (`Brew.bean`), `CASCADE`
  — только для зависимых объектов (профиль пользователя).
- `null=True` — только если «отсутствует» отличается от пустой строки.
  Строки — `blank=True`, `default=""`.
- Без «резервных» колонок и soft delete по умолчанию (YAGNI).

## 2. Ограничения и индексы

- Инвариант, который держит БД, — `CheckConstraint` в `Meta.constraints`.
  Django 5.2: параметр `condition`, не `check`.

```python
class Meta:
    constraints = [
        models.CheckConstraint(
            condition=models.Q(rating__gte=1) & models.Q(rating__lte=5),
            name="brew_rating_range",
        ),
        models.CheckConstraint(
            condition=models.Q(coffee_g__gt=0),
            name="brew_coffee_g_positive",
        ),
    ]
```

- `unique=True`/`UniqueConstraint` — для настоящих уникальностей.
- Индекс — только под конкретный запрос, который уже появился. Не
  проектируй «на будущее».
- Имя constraint'а — явное: `<table>_<rule>`; без автоимён.

## 3. Запросы

- Только ORM: `filter`, `select_related`, `prefetch_related`,
  `annotate`. Сырой SQL — исключение с комментарием «почему».
- N+1: FK — `select_related`, коллекции — `prefetch_related`. Признак:
  запрос в цикле или обращение к незагруженной связи.
- Массовые операции — `bulk_create`/`update()` одним вызовом, не циклом.
- `IntegrityError` обрабатывается точечно (дубль → 409), не «любая
  ошибка БД → 500».
- Значения — только параметры ORM, без склейки строк.

## 4. Транзакции

- `@transaction.atomic` — на сервисе, один use-case.
- `select_for_update` — только там, где реально возможна гонка, и с
  тестом на неё. По умолчанию не нужен.
- Побочные эффекты (письма, кэш, задачи) — `transaction.on_commit`.
- Долгие внешние вызовы внутри транзакции запрещены.
- `transaction.atomic` во вьюхе или сериализаторе — нарушение слоя.

## 5. Миграции

- Любое изменение схемы — миграция; руками схему не правят.
- `python manage.py makemigrations` → прочитай файл → проверь:
  индексы, constraints, переименования (Django увидит как drop+add).
- Одна миграция — одно изменение. Не редактируй применённую миграцию.
- Данные — отдельная data-миграция; схема и данные не смешиваются.
- Миграции не импортируют код приложения, кроме `apps.get_model`.
- Перед коммитом: `make migrate` на чистой БД и `make test-backend`.
- Откат (`migrate <app> <prev>`) проверяется, если миграция удаляет
  данные.

## 6. Тестовая БД

- pytest-django создаёт `test_<db>` в том же Postgres из compose.
- Тесты идут в контейнере `backend`, `DATABASE_URL` указывает на `db`.
- `--reuse-db` — для скорости локально; в CI — без него.
- `django_db(transaction=True)` — только когда проверяешь `on_commit`
  или реальные транзакции. По умолчанию — обычный `django_db`.

## 7. Чек-лист

- [ ] Модель без бизнес-логики, ограничения в `Meta`.
- [ ] FK с осознанным `on_delete`.
- [ ] Запрос без N+1, с явным `order_by`.
- [ ] Транзакция на сервисе, эффекты в `on_commit`.
- [ ] Миграция прочитана и применена на чистой БД.
- [ ] `makemigrations --check` не находит пропущенных изменений.
