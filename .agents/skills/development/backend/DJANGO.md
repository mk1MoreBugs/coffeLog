# Модуль: Django 6 + DRF

Слои и границы — `shared/ARCHITECTURE.md`. Здесь только Django/DRF.

## 1. Приложение = домен

```
brews/
├── models.py            # схема и связи
├── selectors.py         # чтение: фильтры, order_by, prefetch
├── services.py          # use-case: права, транзакция, запись
├── domain/rules.py      # чистые правила и инварианты
├── api/
│   ├── serializers.py   # вход/выход
│   ├── views.py         # тонкая граница
│   └── urls.py          # app_name = "brews"
├── migrations/
└── tests/
```

Приложения-домены лежат пакетами верхнего уровня в `backend/` рядом с
пакетом проекта `coffeLog/` (классический `startproject`-стиль).
`common/` — сквозное: `errors.py` (`DomainError`) и `api/`
(`exception_handler.py`, `pagination.py`, `health`). Домен не импортирует
`common.api`; `common.errors` — чистый Python.

## 2. View тонкий

Отвечает за разбор входа, вызов сервиса/селектора, статус и
сериализацию. Запрещены ORM, бизнес-правила, `atomic`, `try/except`
вокруг тела.

```python
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def create_brew_view(request: Request) -> Response:
    serializer = BrewCreateSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    brew = create_brew(owner=request.user, **serializer.validated_data)
    return Response(BrewReadSerializer(brew).data, status=201)
```

Чтение: вьюха → селектор → сериализатор, без сервиса.

## 3. Сериализаторы

- Вход и выход — разные классы: `BrewCreateSerializer`,
  `BrewReadSerializer`; `Update` — отдельно, если набор полей другой.
- Вход — `Serializer` с явными полями; выход — `ModelSerializer` с
  `fields` (без `exclude`).
- `Field(...)` задаёт только форму: тип, `required`, `max_length`,
  `allow_blank`. Смысл (диапазоны, правила) — в `domain/rules.py`.
- Имена полей входа = аргументы сервиса, иначе `**validated_data`
  упадёт с `TypeError`.
- `read_only_fields` для ID и дат; `created_at` не принимается с клиента.

## 4. Сервис

- Один сервис = один use-case; имя — глагол (`create_brew`).
- Аргументы только именованные, зависимости — параметры, не глобалы.
- Права — здесь: объект ищется с `owner=owner`, чужая запись → 404,
  не 403 (не раскрываем существование).
- `@transaction.atomic` на функции; эффекты — `transaction.on_commit`.
- Не знает `Request`/`Response`/статусы; возвращает модель.

```python
@transaction.atomic
def create_brew(*, owner: User, bean_id: int, method: str,
                coffee_g: int, water_g: int, water_temp_c: int,
                rating: int, notes: str = "") -> Brew:
    bean = get_bean(bean_id=bean_id, owner=owner)
    validate_brew(method=method, coffee_g=coffee_g, water_g=water_g,
                  water_temp_c=water_temp_c, rating=rating)
    return Brew.objects.create(
        owner=owner, bean=bean, method=method, coffee_g=coffee_g,
        water_g=water_g, water_temp_c=water_temp_c, rating=rating,
        notes=notes)
```

## 5. Селекторы

- Только чтение: `QuerySet`, `list`, `get`; без `create/update/delete`.
- Явный `order_by` — иначе пагинация и тесты нестабильны.
- Связи грузятся явно: `select_related` для FK, `prefetch_related`
  для коллекций.
- Приватные данные — всегда с фильтром по владельцу.
- `get_*_or_raise` возвращает объект или бросает доменную ошибку.
- Список отдаёт вьюха через `paginate_queryset` (20/100), не селектор.

```python
def list_brews(*, owner: User) -> QuerySet[Brew]:
    return (
        Brew.objects.filter(owner=owner)
        .select_related("bean")
        .order_by("-created_at", "-id")
    )
```

## 6. Ошибки

- Домен: `DomainError(code, message)` и наследники в
  `common/errors.py`; коды — строки (`brew_not_found`).
- `common/api/exception_handler.py` — единственное место, где `code`
  превращается в статус: 400 валидация/`invalid_*`, 404 `*_not_found`,
  409 конфликт, 403 права.
- Формат: `{"detail": "...", "code": "..."}` (+ `fields` при 400);
  DRF `ValidationError` обрабатывается там же.
- Трассировки и SQL наружу не отдаются.

## 7. Настройки и URL

- `coffeLog/settings.py` — единый файл настроек; отличия окружений —
  через переменные окружения (env), а не отдельные модули settings.
- `AUTH_USER_MODEL = "accounts.User"` — с первого дня, до миграций.
- Нет обязательной env — приложение падает на старте; паролей в коде нет.
- URL: `path("api/v1/", include(...))`; `app_name`, имена `brews:create`.

## 8. Чек-лист

- [ ] Вьюха без ORM и бизнес-правил.
- [ ] Вход/выход — разные сериализаторы.
- [ ] Сервис с `atomic`, права внутри, без HTTP.
- [ ] Селектор с `order_by`, ошибки — в handler'е.
