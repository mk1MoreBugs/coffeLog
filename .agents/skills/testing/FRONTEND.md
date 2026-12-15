# Модуль: frontend-тесты

Стек: Vitest + `@vue/test-utils` + jsdom. Запуск:
`make test-frontend`.

## 1. Что и где

```
src/modules/brews/
├── store.test.ts          # сценарий стора
├── api.test.ts            # маппинг DTO → модель (если есть)
└── ui/
    ├── BrewCard.vue
    └── BrewCard.test.ts   # рендер и события
```

- Один сценарий — один `describe`/файл.
- Стор и api тестируются без монтирования Vue.
- Компонент тестируется отдельно от стора (presentational получает
  props).
- Страницы/контейнеры отдельно не тестируются, пока нет сложной
  навигации; сценарий покрывается стором + компонентом.

## 2. Стор

Мокаем только `api.ts` модуля:

```ts
import { setActivePinia, createPinia } from "pinia"
import { beforeEach, describe, expect, it, vi } from "vitest"
import { ApiError } from "@/shared/http/client"
import { fetchBrews } from "./api"
import { useBrewsStore } from "./store"

vi.mock("./api")

describe("brews store", () => {
  beforeEach(() => {
    setActivePinia(createPinia())
    vi.mocked(fetchBrews).mockReset()
  })

  it("loads brews into state", async () => {
    vi.mocked(fetchBrews).mockResolvedValue([
      { id: 1, method: "v60", rating: 4 },
    ])
    const store = useBrewsStore()

    await store.load()

    expect(store.items).toHaveLength(1)
    expect(store.isLoading).toBe(false)
    expect(store.error).toBeNull()
  })

  it("stores api error", async () => {
    vi.mocked(fetchBrews).mockRejectedValue(
      new ApiError(500, "server_error", "Server error"),
    )
    const store = useBrewsStore()

    await store.load()

    expect(store.error?.code).toBe("server_error")
    expect(store.items).toEqual([])
  })
})
```

- `setActivePinia(createPinia())` в `beforeEach`.
- Проверяй состояние после действия и аргументы вызова API.
- `reset` моков обязателен — иначе тесты зависят от порядка.

## 3. Компонент

```ts
import { mount } from "@vue/test-utils"
import { describe, expect, it } from "vitest"
import BrewCard from "./BrewCard.vue"

describe("BrewCard", () => {
  it("renders brew and emits select", async () => {
    const wrapper = mount(BrewCard, {
      props: { brew: { id: 1, method: "v60", rating: 4 } },
    })

    expect(wrapper.text()).toContain("v60")

    await wrapper.get("button").trigger("click")
    expect(wrapper.emitted("select")?.[0]).toEqual([1])
  })
})
```

- Ищи элементы по роли/тексту/`data-testid`, не по CSS-классам.
- Ассерты — на видимый текст и `emitted`, не на внутреннее состояние.
- Асинхронное обновление — `await flushPromises()`.
- Никаких snapshot-тестов: они ломаются от любой правки разметки.
- Компонент со стором не монтируй, пока он presentational.

## 4. Запрещено

- Мокать свои стор/сервис внутри компонента (значит, компонент знает
  лишнее — вынеси в page).
- Ждать через `setTimeout`/`sleep`; используй `flushPromises`.
- Тестировать CSS, вёрстку и приватные функции.
- Snapshot всего DOM.
- Тест, который проходит без реализации (проверь, что он падал до кода).

## 5. Чек-лист

- [ ] Тест падал до кода.
- [ ] Мокается только `api.ts`/http, не свои сервисы.
- [ ] Проверены состояние/вывод и побочный эффект (вызов, emit).
- [ ] Нет snapshot и зависимости от порядка.
- [ ] `make test-frontend` и `make lint-frontend` зелёные.
