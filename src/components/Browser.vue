<template>
  <div class="browser-window" ref="browserRef">
    <div class="window-titlebar" @mousedown="handleTitlebarMouseDown">
      <div class="titlebar-icon">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="#60a5fa">
          <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z"/>
        </svg>
      </div>
      <div class="titlebar-title">{{ activeTab?.title || '浏览器' }}</div>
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
    
    <div class="tab-bar">
      <div 
        v-for="tab in tabs" 
        :key="tab.id"
        class="tab-item"
        :class="{ active: activeTabId === tab.id }"
        @click="switchTab(tab.id)"
      >
        <div class="tab-favicon" v-if="tab.favicon">
          <img :src="tab.favicon" alt="" @error="tab.favicon = null" />
        </div>
        <div class="tab-favicon default" v-else>
          <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2z"/>
          </svg>
        </div>
        <span class="tab-title">{{ tab.title || '新标签页' }}</span>
        <button class="tab-close" @click.stop="closeTab(tab.id)" v-if="tabs.length > 1">
          <svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor">
            <path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/>
          </svg>
        </button>
      </div>
      <button class="tab-new" @click="createNewTab" title="新建标签页">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
          <path d="M19 13h-6v6h-2v-6H5v-2h6V5h2v6h6v2z"/>
        </svg>
      </button>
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
          @focus="selectAddressInput"
          placeholder="输入网址或搜索词"
          ref="addressInputRef"
        />
        <button class="go-btn" @click="navigateToAddress" title="访问">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z"/>
          </svg>
        </button>
      </div>
      
      <div class="toolbar-actions">
        <button class="nav-btn" @click="openNewTab" title="在新标签页打开">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/>
          </svg>
        </button>
        <button class="nav-btn" @click="openInNewWindow" title="在新窗口打开">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M19 19H5V5h7V3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/>
          </svg>
        </button>
      </div>
    </div>
    
    <div class="browser-content" v-if="activeTab">
      <div v-if="activeTab.isLoading" class="loading-overlay">
        <div class="spinner"></div>
        <div class="loading-text">加载中...</div>
      </div>
      
      <div v-if="activeTab.showError" class="error-overlay">
        <div class="error-icon">
          <svg width="64" height="64" viewBox="0 0 24 24" fill="#f87171">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-2h2v2zm0-4h-2V7h2v6z"/>
          </svg>
        </div>
        <div class="error-title">无法访问此页面</div>
        <div class="error-message">{{ activeTab.errorMessage }}</div>
        <div class="error-tips">
          <p>• 检查网址是否正确</p>
          <p>• 部分网站禁止在iframe中嵌入（CORS策略限制）</p>
          <p>• 建议使用"在新窗口打开"功能</p>
        </div>
        <div class="error-buttons">
          <button class="error-btn" @click="refresh">重试</button>
          <button class="error-btn primary" @click="openInNewWindow">在新窗口打开</button>
        </div>
      </div>
      
      <iframe 
        v-if="!activeTab.showError"
        :key="activeTab.id + '-' + activeTab.iframeKey"
        ref="iframeRef"
        :src="activeTab.url"
        class="browser-iframe"
        @load="handleIframeLoad"
        @error="handleIframeError"
        sandbox="allow-same-origin allow-scripts allow-popups allow-forms allow-popups-to-escape-sandbox"
      ></iframe>
    </div>
    
    <div class="browser-statusbar" v-if="activeTab?.url">
      <div class="status-text">{{ activeTab?.url }}</div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, nextTick, watch } from 'vue'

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

let tabIdCounter = 1

const createTab = (url = 'https://www.baidu.com', title = '新标签页') => {
  return {
    id: `tab-${tabIdCounter++}`,
    url: url,
    title: title,
    favicon: null,
    history: [url],
    historyIndex: 0,
    isLoading: true,
    showError: false,
    errorMessage: '',
    iframeKey: 0
  }
}

const tabs = ref([createTab(props.initialUrl)])
const activeTabId = ref(tabs.value[0].id)
const addressInput = ref(props.initialUrl)

const activeTab = computed(() => {
  return tabs.value.find(tab => tab.id === activeTabId.value)
})

const canGoBack = computed(() => {
  if (!activeTab.value) return false
  return activeTab.value.historyIndex > 0
})

const canGoForward = computed(() => {
  if (!activeTab.value) return false
  return activeTab.value.historyIndex < activeTab.value.history.length - 1
})

const isSecure = computed(() => {
  if (!activeTab.value) return false
  return activeTab.value.url.startsWith('https://')
})

const selectAddressInput = () => {
  nextTick(() => {
    addressInputRef.value?.select()
  })
}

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

const navigateToUrl = (url, newTab = false) => {
  const normalizedUrl = normalizeUrl(url)
  if (!normalizedUrl) return
  
  if (newTab) {
    const newTabObj = createTab(normalizedUrl)
    tabs.value.push(newTabObj)
    activeTabId.value = newTabObj.id
    addressInput.value = normalizedUrl
    return
  }
  
  if (!activeTab.value) return
  
  activeTab.value.isLoading = true
  activeTab.value.showError = false
  activeTab.value.errorMessage = ''
  
  activeTab.value.history = activeTab.value.history.slice(0, activeTab.value.historyIndex + 1)
  activeTab.value.history.push(normalizedUrl)
  activeTab.value.historyIndex = activeTab.value.history.length - 1
  
  activeTab.value.url = normalizedUrl
  activeTab.value.iframeKey++
  addressInput.value = normalizedUrl
}

const navigateToAddress = () => {
  navigateToUrl(addressInput.value)
}

const goBack = () => {
  if (!activeTab.value || !canGoBack.value) return
  
  activeTab.value.historyIndex--
  activeTab.value.url = activeTab.value.history[activeTab.value.historyIndex]
  activeTab.value.iframeKey++
  activeTab.value.isLoading = true
  activeTab.value.showError = false
  addressInput.value = activeTab.value.url
}

const goForward = () => {
  if (!activeTab.value || !canGoForward.value) return
  
  activeTab.value.historyIndex++
  activeTab.value.url = activeTab.value.history[activeTab.value.historyIndex]
  activeTab.value.iframeKey++
  activeTab.value.isLoading = true
  activeTab.value.showError = false
  addressInput.value = activeTab.value.url
}

const refresh = () => {
  if (!activeTab.value) return
  
  activeTab.value.isLoading = true
  activeTab.value.showError = false
  activeTab.value.errorMessage = ''
  activeTab.value.iframeKey++
}

const goHome = () => {
  navigateToUrl('https://www.baidu.com')
}

const createNewTab = () => {
  const newTab = createTab('https://www.baidu.com', '新标签页')
  tabs.value.push(newTab)
  activeTabId.value = newTab.id
  addressInput.value = 'https://www.baidu.com'
  nextTick(() => {
    addressInputRef.value?.focus()
    addressInputRef.value?.select()
  })
}

const switchTab = (tabId) => {
  activeTabId.value = tabId
  const tab = tabs.value.find(t => t.id === tabId)
  if (tab) {
    addressInput.value = tab.url
  }
}

const closeTab = (tabId) => {
  if (tabs.value.length <= 1) return
  
  const index = tabs.value.findIndex(t => t.id === tabId)
  if (index > -1) {
    tabs.value.splice(index, 1)
    if (activeTabId.value === tabId) {
      const newIndex = Math.min(index, tabs.value.length - 1)
      activeTabId.value = tabs.value[newIndex].id
      addressInput.value = tabs.value[newIndex].url
    }
  }
}

const openNewTab = () => {
  if (!activeTab.value) return
  navigateToUrl(addressInput.value, true)
}

const handleIframeLoad = () => {
  if (!activeTab.value) return
  
  activeTab.value.isLoading = false
  activeTab.value.showError = false
  
  try {
    if (iframeRef.value && iframeRef.value.contentDocument) {
      activeTab.value.title = iframeRef.value.contentDocument.title || '浏览器'
    }
  } catch (err) {
    console.log('无法访问iframe内容（跨域限制）')
  }
}

const handleIframeError = () => {
  if (!activeTab.value) return
  
  activeTab.value.isLoading = false
  activeTab.value.showError = true
  activeTab.value.errorMessage = '该网站禁止在iframe中嵌入，请尝试在新窗口中打开。'
}

const openInNewWindow = () => {
  if (!activeTab.value) return
  window.open(activeTab.value.url, '_blank')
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

watch(activeTab, (newTab) => {
  if (newTab) {
    addressInput.value = newTab.url
  }
}, { immediate: true })

onMounted(() => {
  windowStartX.value = (window.innerWidth - 1000) / 2
  windowStartY.value = (window.innerHeight - 700) / 2 - 50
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

.tab-bar {
  height: 36px;
  background: #e5e5e5;
  display: flex;
  align-items: flex-end;
  padding: 0 4px;
  gap: 2px;
}

.tab-item {
  height: 32px;
  min-width: 120px;
  max-width: 200px;
  background: #d0d0d0;
  border: 1px solid #bbb;
  border-bottom: none;
  border-radius: 6px 6px 0 0;
  display: flex;
  align-items: center;
  padding: 0 8px;
  gap: 6px;
  cursor: pointer;
  transition: background 0.1s;
}

.tab-item:hover {
  background: #e0e0e0;
}

.tab-item.active {
  background: #fff;
  border-color: #ccc;
  height: 33px;
  margin-bottom: -1px;
}

.tab-favicon {
  width: 16px;
  height: 16px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.tab-favicon img {
  width: 16px;
  height: 16px;
}

.tab-favicon.default {
  color: #60a5fa;
}

.tab-title {
  flex: 1;
  font-size: 12px;
  color: #333;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.tab-close {
  width: 16px;
  height: 16px;
  border: none;
  background: transparent;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #666;
  border-radius: 2px;
  opacity: 0;
  transition: all 0.1s;
}

.tab-item:hover .tab-close {
  opacity: 1;
}

.tab-close:hover {
  background: rgba(0, 0, 0, 0.1);
}

.tab-new {
  width: 28px;
  height: 28px;
  border: none;
  background: transparent;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #666;
  border-radius: 4px;
  transition: all 0.1s;
  margin-bottom: 2px;
}

.tab-new:hover {
  background: rgba(0, 0, 0, 0.1);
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

.nav-buttons, .quick-buttons, .toolbar-actions {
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
