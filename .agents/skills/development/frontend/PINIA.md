# Модуль: Pinia

## 1. Один стор на домен

- `useBrewsStore`, `useBeansStore`; не `useAppStore`/`useLoadingStore`.
- Setup-синтаксис: `defineStore("brews", () => { ... })`.
- В сторе: состояние домена, computed-геттеры, асинхронные действия.
- В сторе нет DOM, вёрстки, роутера и `fetch` напрямую — только
  `api.ts` модуля.

```ts
import { defineStore } from "pinia"
import { ref } from "vue"
import { ApiError, toApiError } from "@/shared/http/client"
import { fetchBrews } from "./api"

export const useBrewsStore = defineStore("brews", () => {
  const items = ref<Brew[]>([])
  const isLoading = ref(false)
  const error = ref<ApiError | null>(null)

  async function load(): Promise<void> {
    isLoading.value = true
    error.value = null
    try {
      items.value = await fetchBrews()
    } catch (cause) {
      error.value = toApiError(cause)
    } finally {
      isLoading.value = false
    }
  }

  return { items, isLoading, error, load }
})
```

## 2. Использование

- В компоненте: `const store = useBrewsStore()`, состояние —
  `storeToRefs(store)`, действия — напрямую.
- Деструктуризация стора без `storeToRefs` теряет реактивность.
- Компонент не дублирует состояние стора в своём `ref`.
- Ошибки и загрузка живут в сторе, а не в каждом компоненте.

## 3. Границы

- Сторы не импортируют компоненты.
- Стор одного домена не лезет во внутренности другого; общее — через
  `shared`.
- Действие возвращает `Promise<void>` или результат; компонент решает,
  что показать.
- Сброс состояния — явное действие `reset()`, если нужно.

## 4. Антипаттерны

| Признак | Правильно |
|---|---|
| `useAppStore` на всё | стор на домен |
| `const { items } = store` | `storeToRefs(store)` |
| `fetch` в компоненте | действие стора |
| стор знает про router | навигация в page |
| геттер мутирует state | `computed` без побочных эффектов |
