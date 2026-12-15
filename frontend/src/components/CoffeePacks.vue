<template>
  <div class="coffee-packs">
    <h2>Пачки кофе</h2>
    <div v-if="loading" class="loading">Загрузка...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <table v-else class="data-table">
      <thead>
        <tr>
          <th>ID</th>
          <th>Название</th>
          <th>Обжарка</th>
          <th>Вскрытие</th>
          <th>Дескрипторы</th>
          <th>Вендор</th>
          <th>Обработка</th>
          <th>Актуально?</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="pack in packs" :key="pack.id">
          <td>{{ pack.id }}</td>
          <td>{{ pack.name }}</td>
          <td>{{ pack.roast_date }}</td>
          <td>{{ pack.opening_date }}</td>
          <td>{{ pack.descriptors || '-' }}</td>
          <td>{{ pack.vendor || '-' }}</td>
          <td>{{ pack.processing_method || '-' }}</td>
          <td>{{ pack.act ? 'Да' : 'Нет' }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

const packs = ref([])
const loading = ref(true)
const error = ref<string | null>(null)

const fetchPacks = async () => {
  loading.value = true
  try {
    const res = await axios.get('/api/packs/')
    packs.value = res.data
  } catch (e: any) {
    error.value = e.response?.data?.detail || 'Ошибка загрузки'
  } finally {
    loading.value = false
  }
}

onMounted(fetchPacks)
</script>

<style scoped>
table.data-table { width: 100%; border-collapse: collapse; }
th, td { padding: 8px; border: 1px solid #ccc; text-align: left; }
</style>
