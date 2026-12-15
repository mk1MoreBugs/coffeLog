# Модуль: TypeScript

## 1. Инструменты

- `tsc --noEmit` (или `vue-tsc --noEmit`) со `strict: true`.
- ESLint `@typescript-eslint`: `any`, `enum`, `!`, пустой `catch` —
  ошибки.
- Проверка типов — в `make lint-frontend`, не «когда-нибудь».

## 2. Правила

- `any` запрещён. Внешний JSON — `unknown`, затем проверка/приведение в
  `model.ts`.
- `interface` — для объектов и props; `type` — для union и алиасов.
- Вместо `enum` — union строк: `type BrewMethod = "v60" | "aeropress"`.
- `!` (non-null assertion) запрещён; проверяй значение или дай
  `undefined` в типе.
- Ответ API — discriminated union или явный DTO; не «строка с
  договорённостью».
- DTO и доменная модель — разные типы; маппер `toBrew(dto): Brew` в
  `model.ts`.
- Даты — ISO-строки в DTO, `Date`/строка в модели — реши один раз на
  домен.
- `null` и отсутствие поля — разные вещи; в типе это отражено.

## 3. Антипаттерны

| Признак | Правильно |
|---|---|
| `as Brew` после `fetch` | проверить/смапить DTO |
| `any` в аргументе | дженерик или конкретный тип |
| `enum` | union строк |
| `value!` | ранний return / проверка |
| тип API в компоненте | `model.ts` |
