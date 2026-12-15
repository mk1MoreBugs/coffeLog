# Модуль: API-слой фронтенда

## 1. Цепочка

`page → store → modules/<domain>/api.ts → shared/http/client.ts`.

- Компонент и стор не вызывают `fetch` напрямую.
- Транспорт один: base URL, таймаут, заголовки, нормализация ошибок.
- Доменный клиент — функции `fetchBrews(): Promise<Brew[]>` без
  реактивности.
- Маппинг DTO ↔ модель — в `api.ts`/`model.ts`, не в компоненте.
- URL и версия API — в одном месте (`/api/v1`), не в каждом вызове.

## 2. HTTP-клиент

- Алиас `@/` = `src/`; импорты — `@/shared/http/client`.
- `VITE_API_URL` из env; в compose dev — `/api` через proxy Vite.
- Таймаут задан явно через `AbortController`; отменяемые запросы
  принимают `AbortSignal`.
- Заголовки: `Content-Type: application/json`, токен — если появится
  авторизация, в одном интерцепторе.
- Ответ не-2xx → `ApiError { status, code, detail, fields? }`.
- Сеть/таймаут → `ApiError` с `code: "network_error"`.
- Логи без персональных данных.

```ts
export class ApiError extends Error {
  constructor(
    readonly status: number,
    readonly code: string,
    readonly detail: string,
    readonly fields?: Record<string, string[]>,
  ) {
    super(detail)
  }
}
```

## 3. Контракт типов

- DTO — в `model.ts`, один источник на домен.
- Доменная модель и DTO — разные типы; маппер явный.
- Списки — `{ count, next, previous, results }` (DRF), не «иногда
  массив».
- `null` и отсутствие поля — разные вещи.
- Пока нет генератора из OpenAPI, DTO пишется руками; расхождение
  ловится тестом api-слоя.

## 4. Ошибки

- Единый формат API: `{ detail, code }` (+ `fields` при 400).
- Клиент реагирует на `code`, не парсит `detail`.
- Коды → сообщения пользователю — в одном месте (`shared/lib/errors.ts`).
- 400 — ошибки полей в форме, 401 — разлогин, 403 — нет доступа,
  404 — пустое состояние, 409 — конфликт, 429 — лимит.
- Ошибка показывается там, где действие: у поля или тостом.

## 5. Антипаттерны

| Признак | Правильно |
|---|---|
| `fetch` в компоненте | `api.ts` + стор |
| хардкод `localhost` | `VITE_API_URL` |
| разбор `detail` строкой | реагировать на `code` |
| один `api.ts` на всё | по доменам |
| `as Brew` после `fetch` | маппер DTO → модель |
| свой `fetch` в каждом модуле | один `shared/http` |
