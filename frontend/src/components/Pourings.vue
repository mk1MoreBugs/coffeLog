<template>
  <div class="pourings">
    <h2>Вливания</h2>
    <div v-if="loading" class="loading">Загрузка...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <table v-else class="data-table">
      <thead>
        <tr>
          <th>ID</th>
          <th>Время</th>
          <th>№ влив.</th>
          <th>Bloom</th>
          <th>Вес (г)</th>
          <th>Старт</th>
          <th>Конец</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="pouring in pourings" :key="pouring.id">
          <td>{{ pouring.id }}</td>
          <td>{{ pouring.datetime }}</td>
          <td>{{ pouring.pour_number }}</td>
          <td>{{ pouring.is_bloom ? 'Yes' : 'No' }}</td>
          <td>{{ pouring.pour_weight }} g</td>
          <td>{{ pouring.start_time }}</td>
          <td>{{ pouring.end_time || '-' }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

const pourings = ref([])
const loading = ref(true)
const error = ref<string | null>(null)

const fetchPourings = async () => {
  loading.value = true
  try {
    const res = await axios.get('/api/pourings/')
    pourings.value = res.data
  } catch (e: any) {
    error.value = e.response?.data?.detail || 'Ошибка загрузки'
  } finally {
    loading.value = false
  }
}

onMounted(fetchPourings)
</script>

<style scoped>
table.data-table { width: 100%; border-collapse: collapse; }
th, td { padding: 8px; border: 1px solid #ccc; text-align: left; }
</style>
