# Модуль: backend-тесты

Стек: `pytest`, `pytest-django`, DRF `APIClient`, реальный PostgreSQL из
compose. Тесты запускаются в контейнере `backend`.

## 1. Конфигурация

`backend/pytest.ini`:

```ini
[pytest]
DJANGO_SETTINGS_MODULE = config.settings.test
python_files = test_*.py
addopts = -q
```

`config/settings/test.py` использует тот же Postgres: pytest-django сам
создаёт `test_<db>`. SQLite не используется — поведение БД как в проде.

## 2. Фикстуры (`conftest.py`)

```python
@pytest.fixture
def api_client() -> APIClient:
    return APIClient()

@pytest.fixture
def user(db) -> User:
    return User.objects.create_user(username="tester", password="secret")

@pytest.fixture
def auth_client(api_client: APIClient, user: User) -> APIClient:
    api_client.force_authenticate(user=user)
    return api_client
```

- Общие фикстуры — в `apps/<app>/tests/conftest.py` приложения.
- Фабрика — только после третьего дубля однотипного создания.
- Пароли в тестах — явные фиктивные, не из env.

## 3. Тест API-сценария

Файл — `apps/brews/tests/test_create_brew.py`. Один сценарий:

```python
@pytest.mark.django_db
def test_create_brew_saves_brew(auth_client, user, bean):
    # Arrange
    payload = {
        "bean_id": bean.id, "method": "v60", "coffee_g": 18,
        "water_g": 300, "water_temp_c": 92, "rating": 4, "notes": "",
    }

    # Act
    response = auth_client.post(
        reverse("brews:create"), payload, format="json"
    )

    # Assert
    assert response.status_code == 201
    assert response.json()["rating"] == 4
    assert Brew.objects.filter(owner=user, bean=bean).count() == 1
```

Правила:

- URL — только через `reverse("<app>:<name>")`, не строки.
- Аутентификация — `force_authenticate`; тест на 401 — если endpoint
  приватный.
- Проверяй статус, значимые поля ответа и запись в БД.
- Ошибка валидации: 400, `code` в теле; ошибки полей — в `fields`.
- Чужая запись: 404, а не 403 (не раскрываем существование).
- Имя: `test_<действие>_<условие>_<ожидание>`.

## 4. Доменные правила

Чистые функции `domain/rules.py` тестируются напрямую, без БД:

```python
def test_validate_brew_rejects_rating_zero():
    with pytest.raises(InvalidBrew):
        validate_brew(method="v60", coffee_g=18, water_g=300,
                      water_temp_c=92, rating=0)
```

Один тест на границу: 0, 6, отрицательные граммы, пустой метод.

## 5. БД и транзакции

- Обычный тест: `@pytest.mark.django_db` — откат после каждого теста.
- `on_commit`: `@pytest.mark.django_db(transaction=True)` +
  `django_capture_on_commit_callbacks` или проверка после `atomic`.
- БД вручную не чисти — это делает pytest-django.
- `django_assert_num_queries` — только для точечного N+1:

```python
def test_list_brews_has_no_n_plus_one(django_assert_num_queries, auth_client):
    with django_assert_num_queries(2):  # пользователь + список
        auth_client.get(reverse("brews:list"))
```

Число запросов фиксируй после стабилизации запроса; тест на каждый
endpoint не нужен.

## 6. Запрещено

- `unittest.mock` для своих сервисов/селекторов.
- Тесты приватных функций, если есть публичное поведение.
- `time.sleep`, зависимость от текущего времени без фиксации.
- `pytest.skip`/`xfail` без причины и задачи.
- Проверка только `status_code` без проверки эффекта.

## 7. Чек-лист

- [ ] Тест падал до кода.
- [ ] URL через `reverse`, данные явные.
- [ ] Проверены статус, тело и состояние БД.
- [ ] `make test-backend` зелёный.
