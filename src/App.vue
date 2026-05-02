<template>
  <div class="app">
    <WindowsDesktop :user="currentUser" />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import WindowsDesktop from './components/WindowsDesktop.vue'

const currentUser = ref({ username: 'Guest' })
</script>

<style scoped>
.app {
  width: 100%;
  height: 100%;
}
</style>
