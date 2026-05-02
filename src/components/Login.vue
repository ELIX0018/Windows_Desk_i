<template>
  <div class="login-screen">
    <div class="login-bg"></div>
    <div class="login-content" @click="showPasswordInput">
      <div class="time-display">
        <div class="time">{{ currentTime }}</div>
        <div class="date">{{ currentDate }}</div>
      </div>
    </div>
    
    <div class="login-panel" v-show="showPanel">
      <div class="user-avatar">
        <svg width="120" height="120" viewBox="0 0 120 120">
          <circle cx="60" cy="60" r="60" fill="#333"/>
          <circle cx="60" cy="45" r="25" fill="#666"/>
          <ellipse cx="60" cy="95" rx="35" ry="25" fill="#666"/>
        </svg>
      </div>
      <div class="user-name">{{ username }}</div>
      <div class="password-input-container">
        <input 
          type="password" 
          v-model="password" 
          placeholder="密码" 
          @keyup.enter="handleLogin"
          ref="passwordInput"
          class="password-input"
        />
      </div>
      <button class="submit-btn" @click="handleLogin">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
          <path d="M8.59 16.59L13.17 12 8.59 7.41 10 6l6 6-6 6-1.41-1.41z"/>
        </svg>
      </button>
      <div class="error-msg" v-if="errorMsg">{{ errorMsg }}</div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, nextTick, watch } from 'vue'
import { login as loginApi } from '../api'

const emit = defineEmits(['login'])

const currentTime = ref('')
const currentDate = ref('')
const showPanel = ref(false)
const username = ref('用户')
const password = ref('')
const errorMsg = ref('')
const passwordInput = ref(null)
const isLoggingIn = ref(false)

const defaultUsers = [
  { username: 'admin', password: '123456' },
  { username: 'user', password: 'user123' }
]

let timeInterval = null

const updateTime = () => {
  const now = new Date()
  currentTime.value = now.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
  currentDate.value = now.toLocaleDateString('zh-CN', { 
    year: 'numeric', 
    month: 'long', 
    day: 'numeric',
    weekday: 'long'
  })
}

const showPasswordInput = () => {
  showPanel.value = true
  nextTick(() => {
    passwordInput.value?.focus()
  })
}

const handleLogin = async () => {
  errorMsg.value = ''
  isLoggingIn.value = true
  
  const matchedUser = defaultUsers.find(u => u.password === password.value)
  if (matchedUser) {
    username.value = matchedUser.username
  }
  
  try {
    const response = await loginApi(username.value, password.value)
    if (response.success) {
      emit('login', response.user || { username: username.value })
    } else {
      if (matchedUser) {
        emit('login', { username: matchedUser.username })
      } else {
        errorMsg.value = response.message || '密码不正确，请重试。'
        password.value = ''
        nextTick(() => {
          passwordInput.value?.focus()
        })
      }
    }
  } catch (err) {
    if (matchedUser) {
      emit('login', { username: matchedUser.username })
    } else {
      errorMsg.value = '密码不正确，请重试。'
      password.value = ''
      nextTick(() => {
        passwordInput.value?.focus()
      })
    }
  } finally {
    isLoggingIn.value = false
  }
}

watch(showPanel, (val) => {
  if (val) {
    nextTick(() => {
      passwordInput.value?.focus()
    })
  }
})

onMounted(() => {
  updateTime()
  timeInterval = setInterval(updateTime, 1000)
})

onUnmounted(() => {
  if (timeInterval) {
    clearInterval(timeInterval)
  }
})
</script>

<style scoped>
.login-screen {
  width: 100%;
  height: 100%;
  position: relative;
  overflow: hidden;
}

.login-bg {
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #1e5799 0%, #2989d8 50%, #207cca 51%, #7db9e8 100%);
  position: absolute;
  top: 0;
  left: 0;
}

.login-content {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  align-items: center;
  padding-bottom: 150px;
  position: relative;
  z-index: 1;
  cursor: pointer;
}

.time-display {
  text-align: center;
  color: white;
  text-shadow: 0 2px 4px rgba(0,0,0,0.3);
}

.time {
  font-size: 80px;
  font-weight: 100;
  line-height: 1;
  margin-bottom: 10px;
}

.date {
  font-size: 24px;
  font-weight: 300;
}

.login-panel {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  display: flex;
  flex-direction: column;
  align-items: center;
  z-index: 2;
}

.user-avatar {
  margin-bottom: 20px;
}

.user-name {
  color: white;
  font-size: 24px;
  margin-bottom: 20px;
  text-shadow: 0 1px 2px rgba(0,0,0,0.5);
}

.password-input-container {
  margin-bottom: 15px;
}

.password-input {
  width: 280px;
  height: 36px;
  padding: 0 12px;
  border: none;
  border-radius: 0;
  font-size: 14px;
  outline: none;
  background: rgba(255, 255, 255, 0.95);
}

.password-input::placeholder {
  color: #999;
}

.submit-btn {
  width: 36px;
  height: 36px;
  background: #0078d7;
  border: none;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  margin-left: auto;
  margin-right: auto;
}

.submit-btn:hover {
  background: #106ebe;
}

.error-msg {
  color: #ff6b6b;
  font-size: 13px;
  margin-top: 15px;
  text-shadow: 0 1px 2px rgba(0,0,0,0.5);
}
</style>
