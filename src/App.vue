<template>
  <div class="app">
    <Login v-if="!isLoggedIn" @login="handleLogin" />
    <WindowsDesktop v-else :user="currentUser" @logout="handleLogout" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import Login from './components/Login.vue'
import WindowsDesktop from './components/WindowsDesktop.vue'

const isLoggedIn = ref(false)
const currentUser = ref(null)

const handleLogin = (user) => {
  isLoggedIn.value = true
  currentUser.value = user
  localStorage.setItem('currentUser', JSON.stringify(user))
}

const handleLogout = () => {
  isLoggedIn.value = false
  currentUser.value = null
  localStorage.removeItem('currentUser')
}

onMounted(() => {
  const savedUser = localStorage.getItem('currentUser')
  if (savedUser) {
    currentUser.value = JSON.parse(savedUser)
    isLoggedIn.value = true
  }
})
</script>

<style scoped>
.app {
  width: 100%;
  height: 100%;
}
</style>
