<template>
  <div id="app">
    <nav class="navbar">
      <router-link to="/pourings">Вливания</router-link> | 
      <router-link to="/packs">Пачки кофе</router-link> | 
      <router-link to="/water">Вода</router-link> | 
      <router-link to="/grinders">Кофемолки</router-link> |
      <router-link to="/sessions">Сессии</router-link>
    </nav>
    <main>
      <router-view />
    </main>
  </div>
</template>

<script setup lang="ts">
</script>

<style>
#app {
  font-family: Arial, sans-serif;
}
.navbar {
  padding: 1rem;
  background: #2e7d32;
}
.main {
  min-height: calc(100vh - 60px);
}
</style>
