<template>
  <div class="browser-window" ref="browserRef">
    <div class="window-titlebar" @mousedown="handleTitlebarMouseDown">
      <div class="titlebar-icon">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="#60a5fa">
          <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z"/>
        </svg>
      </div>
      <div class="titlebar-title">{{ currentTitle || '浏览器' }}</div>
      <div class="titlebar-controls">
        <button class="control-btn minimize" @click="handleMinimize">
          <svg width="10" height="10" viewBox="0 0 24 24" fill="currentColor">
            <path d="M19 13H5v-2h14v2z"/>
          </svg>
        </button>
        <button class="control-btn maximize" @click="toggleMaximize">
          <svg width="10" height="10" viewBox="0 0 24 24" fill="currentColor">
            <path v-if="!isMaximized" d="M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm0 16H5V5h14v14z"/>
            <path v-else d="M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm0 16H5V5h14v14z"/>
            <path v-if="isMaximized" d="M5 3v2h2V5h10v2h2V5c0-1.1-.9-2-2-2H7c-1.1 0-2 .9-2 2zm10 6H7c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h8c1.1 0 2-.9 2-2V11c0-1.1-.9-2-2-2zm0 12H7V11h8v10z" fill="currentColor"/>
          </svg>
        </button>
        <button class="control-btn close" @click="handleClose">
          <svg width="10" height="10" viewBox="0 0 24 24" fill="currentColor">
            <path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/>
          </svg>
        </button>
      </div>
    </div>
    
    <div class="browser-toolbar">
      <div class="nav-buttons">
        <button class="nav-btn" @click="goBack" :disabled="!canGoBack" title="后退">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M20 11H7.83l5.59-5.59L12 4l-8 8 8 8 1.41-1.41L7.83 13H20v-2z"/>
          </svg>
        </button>
        <button class="nav-btn" @click="goForward" :disabled="!canGoForward" title="前进">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M12 4l-1.41 1.41L16.17 11H4v2h12.17l-5.58 5.59L12 20l8-8z"/>
          </svg>
        </button>
        <button class="nav-btn" @click="refresh" title="刷新">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M17.65 6.35C16.2 4.9 14.21 4 12 4c-4.42 0-7.99 3.58-7.99 8s3.57 8 7.99 8c3.73 0 6.84-2.55 7.73-6h-2.08c-.82 2.33-3.04 4-5.65 4-3.31 0-6-2.69-6-6s2.69-6 6-6c1.66 0 3.14.69 4.22 1.78L13 11h7V4l-2.35 2.35z"/>
          </svg>
        </button>
        <button class="nav-btn" @click="goHome" title="主页">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M10 20v-6h4v6h5v-8h3L12 3 2 12h3v8z"/>
          </svg>
        </button>
      </div>
      
      <div class="address-bar">
        <div class="address-secure" v-if="isSecure">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="#4ade80">
            <path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16l-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z"/>
          </svg>
        </div>
        <input 
          type="text" 
          class="address-input" 
          v-model="addressInput" 
          @keyup.enter="navigateToAddress"
          placeholder="输入网址"
          ref="addressInputRef"
        />
        <button class="go-btn" @click="navigateToAddress">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z"/>
          </svg>
        </button>
      </div>
      
      <div class="quick-buttons">
        <button class="nav-btn" @click="navigateToUrl('https://www.baidu.com')" title="百度">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="#333">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8s3.59-8 8-8 8 3.59 8 8-3.59 8-8 8zm-1-13h2v6h-2zm0 8h2v2h-2z"/>
          </svg>
        </button>
        <button class="nav-btn" @click="navigateToUrl('https://www.bing.com')" title="Bing">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="#00809d">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8s3.59-8 8-8 8 3.59 8 8-3.59 8-8 8z"/>
          </svg>
        </button>
        <button class="nav-btn" @click="navigateToUrl('https://www.google.com')" title="Google">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="#4285f4">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8s3.59-8 8-8 8 3.59 8 8-3.59 8-8 8z"/>
          </svg>
        </button>
      </div>
    </div>
    
    <div class="browser-content">
      <div v-if="isLoading" class="loading-overlay">
        <div class="spinner"></div>
        <div class="loading-text">加载中...</div>
      </div>
      
      <div v-if="showError" class="error-overlay">
        <div class="error-icon">
          <svg width="64" height="64" viewBox="0 0 24 24" fill="#f87171">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-2h2v2zm0-4h-2V7h2v6z"/>
          </svg>
        </div>
        <div class="error-title">无法访问此页面</div>
        <div class="error-message">{{ errorMessage }}</div>
        <div class="error-tips">
          <p>• 检查网址是否正确</p>
          <p>• 部分网站禁止在iframe中嵌入</p>
          <p>• 请尝试使用代理模式或直接在新窗口打开</p>
        </div>
        <div class="error-buttons">
          <button class="error-btn" @click="refresh">重试</button>
          <button class="error-btn primary" @click="openInNewWindow">在新窗口打开</button>
        </div>
      </div>
      
      <iframe 
        v-if="!showError"
        ref="iframeRef"
        :src="currentUrl"
        class="browser-iframe"
        @load="handleIframeLoad"
        @error="handleIframeError"
        sandbox="allow-same-origin allow-scripts allow-popups allow-forms"
      ></iframe>
    </div>
    
    <div class="browser-statusbar" v-if="currentUrl">
      <div class="status-text">{{ currentUrl }}</div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'

const props = defineProps({
  initialUrl: {
    type: String,
    default: 'https://www.baidu.com'
  }
})

const emit = defineEmits(['close'])

const browserRef = ref(null)
const iframeRef = ref(null)
const addressInputRef = ref(null)
const isMaximized = ref(false)
const isDragging = ref(false)
const dragStartX = ref(0)
const dragStartY = ref(0)
const windowStartX = ref(0)
const windowStartY = ref(0)

const currentUrl = ref(props.initialUrl)
const addressInput = ref(props.initialUrl)
const currentTitle = ref('浏览器')
const isLoading = ref(false)
const showError = ref(false)
const errorMessage = ref('')

const history = ref([props.initialUrl])
const historyIndex = ref(0)

const canGoBack = computed(() => historyIndex.value > 0)
const canGoForward = computed(() => historyIndex.value < history.value.length - 1)
const isSecure = computed(() => currentUrl.value.startsWith('https://'))

const normalizeUrl = (url) => {
  if (!url) return ''
  
  url = url.trim()
  
  if (!url.startsWith('http://') && !url.startsWith('https://')) {
    if (url.includes('.') && !url.includes(' ')) {
      url = 'https://' + url
    } else {
      url = 'https://www.baidu.com/s?wd=' + encodeURIComponent(url)
    }
  }
  
  return url
}

const navigateToUrl = (url) => {
  const normalizedUrl = normalizeUrl(url)
  if (!normalizedUrl) return
  
  isLoading.value = true
  showError.value = false
  errorMessage.value = ''
  
  history.value = history.value.slice(0, historyIndex.value + 1)
  history.value.push(normalizedUrl)
  historyIndex.value = history.value.length - 1
  
  currentUrl.value = normalizedUrl
  addressInput.value = normalizedUrl
}

const navigateToAddress = () => {
  navigateToUrl(addressInput.value)
}

const goBack = () => {
  if (canGoBack.value) {
    historyIndex.value--
    currentUrl.value = history.value[historyIndex.value]
    addressInput.value = currentUrl.value
    isLoading.value = true
    showError.value = false
  }
}

const goForward = () => {
  if (canGoForward.value) {
    historyIndex.value++
    currentUrl.value = history.value[historyIndex.value]
    addressInput.value = currentUrl.value
    isLoading.value = true
    showError.value = false
  }
}

const refresh = () => {
  isLoading.value = true
  showError.value = false
  errorMessage.value = ''
  
  const tempUrl = currentUrl.value
  currentUrl.value = 'about:blank'
  
  setTimeout(() => {
    currentUrl.value = tempUrl
  }, 100)
}

const goHome = () => {
  navigateToUrl('https://www.baidu.com')
}

const handleIframeLoad = () => {
  isLoading.value = false
  showError.value = false
  
  try {
    if (iframeRef.value && iframeRef.value.contentDocument) {
      currentTitle.value = iframeRef.value.contentDocument.title || '浏览器'
    }
  } catch (err) {
    console.log('无法访问iframe内容（跨域限制）')
  }
}

const handleIframeError = () => {
  isLoading.value = false
  showError.value = true
  errorMessage.value = '该网站禁止在iframe中嵌入，请尝试在新窗口中打开。'
}

const openInNewWindow = () => {
  window.open(currentUrl.value, '_blank')
}

const handleTitlebarMouseDown = (e) => {
  if (e.target.closest('.control-btn')) return
  if (isMaximized.value) return
  
  isDragging.value = true
  dragStartX.value = e.clientX
  dragStartY.value = e.clientY
  
  const rect = browserRef.value.getBoundingClientRect()
  windowStartX.value = rect.left
  windowStartY.value = rect.top
  
  document.addEventListener('mousemove', handleMouseMove)
  document.addEventListener('mouseup', handleMouseUp)
}

const handleMouseMove = (e) => {
  if (!isDragging.value) return
  
  const deltaX = e.clientX - dragStartX.value
  const deltaY = e.clientY - dragStartY.value
  
  windowStartX.value += deltaX
  windowStartY.value += deltaY
  
  dragStartX.value = e.clientX
  dragStartY.value = e.clientY
}

const handleMouseUp = () => {
  isDragging.value = false
  document.removeEventListener('mousemove', handleMouseMove)
  document.removeEventListener('mouseup', handleMouseUp)
}

const handleMinimize = (e) => {
  e.stopPropagation()
}

const toggleMaximize = (e) => {
  e.stopPropagation()
  isMaximized.value = !isMaximized.value
}

const handleClose = () => {
  emit('close')
}

onMounted(() => {
  windowStartX.value = (window.innerWidth - 1000) / 2
  windowStartY.value = (window.innerHeight - 700) / 2 - 50
  isLoading.value = true
})

onUnmounted(() => {
  document.removeEventListener('mousemove', handleMouseMove)
  document.removeEventListener('mouseup', handleMouseUp)
})
</script>

<style scoped>
.browser-window {
  position: fixed;
  display: flex;
  flex-direction: column;
  background: #fff;
  border: 1px solid #ccc;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  z-index: 1000;
  width: 1000px;
  height: 700px;
  left: v-bind('windowStartX + "px"');
  top: v-bind('windowStartY + "px"');
}

.browser-window {
  width: v-bind('isMaximized ? "100%" : "1000px"');
  height: v-bind('isMaximized ? "calc(100% - 48px)" : "700px"');
  left: v-bind('isMaximized ? "0" : windowStartX + "px"');
  top: v-bind('isMaximized ? "0" : windowStartY + "px"');
}

.window-titlebar {
  height: 32px;
  background: #f3f3f3;
  border-bottom: 1px solid #e0e0e0;
  display: flex;
  align-items: center;
  padding: 0 4px;
  cursor: default;
}

.titlebar-icon {
  width: 16px;
  height: 16px;
  margin-right: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.titlebar-title {
  flex: 1;
  color: #333;
  font-size: 12px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.titlebar-controls {
  display: flex;
  align-items: center;
  gap: 0;
}

.control-btn {
  width: 46px;
  height: 32px;
  border: none;
  background: transparent;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #666;
  transition: background 0.1s;
}

.control-btn:hover {
  background: #e5e5e5;
}

.control-btn.close:hover {
  background: #e81123;
  color: white;
}

.browser-toolbar {
  height: 40px;
  background: #f3f3f3;
  border-bottom: 1px solid #e0e0e0;
  display: flex;
  align-items: center;
  padding: 0 8px;
  gap: 8px;
}

.nav-buttons, .quick-buttons {
  display: flex;
  gap: 2px;
}

.nav-btn {
  width: 32px;
  height: 32px;
  border: none;
  background: transparent;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #666;
  border-radius: 4px;
  transition: all 0.1s;
}

.nav-btn:hover:not(:disabled) {
  background: #e5e5e5;
  color: #333;
}

.nav-btn:disabled {
  opacity: 0.4;
  cursor: default;
}

.address-bar {
  flex: 1;
  height: 32px;
  background: #fff;
  border: 1px solid #ccc;
  border-radius: 4px;
  display: flex;
  align-items: center;
  padding: 0 8px;
  gap: 6px;
}

.address-bar:focus-within {
  border-color: #60a5fa;
}

.address-secure {
  display: flex;
  align-items: center;
}

.address-input {
  flex: 1;
  border: none;
  outline: none;
  font-size: 13px;
  color: #333;
  background: transparent;
}

.address-input::placeholder {
  color: #999;
}

.go-btn {
  width: 24px;
  height: 24px;
  border: none;
  background: transparent;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #666;
  border-radius: 4px;
}

.go-btn:hover {
  background: #e5e5e5;
}

.browser-content {
  flex: 1;
  position: relative;
  background: #fff;
  overflow: hidden;
}

.browser-iframe {
  width: 100%;
  height: 100%;
  border: none;
}

.loading-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: #fff;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  z-index: 10;
}

.spinner {
  width: 40px;
  height: 40px;
  border: 3px solid #f3f3f3;
  border-top: 3px solid #60a5fa;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.loading-text {
  margin-top: 16px;
  font-size: 14px;
  color: #666;
}

.error-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: #fafafa;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  z-index: 10;
  padding: 40px;
}

.error-icon {
  margin-bottom: 24px;
}

.error-title {
  font-size: 20px;
  font-weight: 600;
  color: #333;
  margin-bottom: 12px;
}

.error-message {
  font-size: 14px;
  color: #666;
  margin-bottom: 24px;
  text-align: center;
}

.error-tips {
  font-size: 13px;
  color: #999;
  text-align: left;
  margin-bottom: 24px;
}

.error-tips p {
  margin: 4px 0;
}

.error-buttons {
  display: flex;
  gap: 12px;
}

.error-btn {
  padding: 8px 24px;
  border: 1px solid #ccc;
  background: #fff;
  border-radius: 4px;
  cursor: pointer;
  font-size: 13px;
  color: #333;
  transition: all 0.1s;
}

.error-btn:hover {
  background: #f3f3f3;
}

.error-btn.primary {
  background: #60a5fa;
  border-color: #60a5fa;
  color: white;
}

.error-btn.primary:hover {
  background: #3b82f6;
}

.browser-statusbar {
  height: 24px;
  background: #f3f3f3;
  border-top: 1px solid #e0e0e0;
  display: flex;
  align-items: center;
  padding: 0 12px;
}

.status-text {
  font-size: 12px;
  color: #666;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
</style>
