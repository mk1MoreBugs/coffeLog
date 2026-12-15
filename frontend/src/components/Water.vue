<template>
  <div class="water">
    <h2>Вода</h2>
    <div v-if="loading" class="loading">Загрузка...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <table v-else class="data-table">
      <thead>
        <tr>
          <th>ID</th>
          <th>Название</th>
          <th>Дата</th>
          <th>PPM</th>
          <th>Актуально?</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="water in waters" :key="water.id">
          <td>{{ water.id }}</td>
          <td>{{ water.name }}</td>
          <td>{{ water.date }}</td>
          <td>{{ water.ppm || '-' }}</td>
          <td>{{ water.act ? 'Да' : 'Нет' }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

const waters = ref([])
const loading = ref(true)
const error = ref<string | null>(null)

const fetchWaters = async () => {
  loading.value = true
  try {
    const res = await axios.get('/api/water/')
    waters.value = res.data
  } catch (e: any) {
    error.value = e.response?.data?.detail || 'Ошибка загрузки'
  } finally {
    loading.value = false
  }
}

onMounted(fetchWaters)
</script>

<style scoped>
table.data-table { width: 100%; border-collapse: collapse; }
th, td { padding: 8px; border: 1px solid #ccc; text-align: left; }
</style>
