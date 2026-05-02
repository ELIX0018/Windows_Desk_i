<template>
  <div class="notepad-window" :style="windowStyle" ref="windowRef">
    <div class="window-titlebar" @mousedown="handleTitlebarMouseDown">
      <div class="titlebar-icon">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="#0078d7">
          <path d="M14 2H6c-1.1 0-1.99.9-1.99 2L4 20c0 1.1.89 2 1.99 2H18c1.1 0 2-.9 2-2V8l-6-6zm2 16H8v-2h8v2zm0-4H8v-2h8v2zm-3-5V3.5L18.5 9H13z"/>
        </svg>
      </div>
      <div class="titlebar-title">{{ windowTitle }}</div>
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
    
    <div class="window-menubar">
      <div class="menu-item" @click="toggleFileMenu">
        文件(F)
        <div class="dropdown-menu" v-if="fileMenuOpen" @click.stop>
          <div class="dropdown-item" @click="handleNew">新建(N)</div>
          <div class="dropdown-item" @click="handleOpen">打开(O)...</div>
          <div class="dropdown-item" @click="handleSave">保存(S)</div>
          <div class="dropdown-item" @click="handleSaveAs">另存为(A)...</div>
          <div class="dropdown-divider"></div>
          <div class="dropdown-item" @click="handlePageSetup">页面设置(U)...</div>
          <div class="dropdown-item" @click="handlePrint">打印(P)...</div>
          <div class="dropdown-divider"></div>
          <div class="dropdown-item" @click="handleClose">退出(X)</div>
        </div>
      </div>
      <div class="menu-item">编辑(E)</div>
      <div class="menu-item">格式(O)</div>
      <div class="menu-item">查看(V)</div>
      <div class="menu-item">帮助(H)</div>
    </div>
    
    <div class="window-content">
      <textarea 
        v-model="fileContent"
        class="notepad-textarea"
        placeholder="在此输入文本..."
        spellcheck="false"
      ></textarea>
    </div>
    
    <div class="window-statusbar">
      <div class="statusbar-item">Ln {{ currentLine }}, Col {{ currentCol }}</div>
      <div class="statusbar-divider"></div>
      <div class="statusbar-item">{{ encoding }}</div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, watch, nextTick } from 'vue'

const props = defineProps({
  fileData: {
    type: Object,
    default: null
  }
})

const emit = defineEmits(['close', 'save'])

const windowRef = ref(null)
const isMaximized = ref(false)
const isDragging = ref(false)
const fileMenuOpen = ref(false)
const dragStartX = ref(0)
const dragStartY = ref(0)
const windowStartX = ref(0)
const windowStartY = ref(0)

const fileName = ref(props.fileData?.name || '未命名')
const fileContent = ref(props.fileData?.content || '')
const isModified = ref(false)

const windowTitle = computed(() => {
  return `${isModified.value ? '*' : ''}${fileName.value} - 记事本`
})

const windowStyle = computed(() => ({
  width: isMaximized.value ? '100%' : '600px',
  height: isMaximized.value ? 'calc(100% - 48px)' : '400px',
  left: isMaximized.value ? '0' : (windowStartX.value + 'px'),
  top: isMaximized.value ? '0' : (windowStartY.value + 'px'),
  position: 'fixed',
  zIndex: 100
}))

const currentLine = ref(1)
const currentCol = ref(1)
const encoding = ref('UTF-8')

watch(fileContent, () => {
  isModified.value = true
})

const toggleFileMenu = (e) => {
  e.stopPropagation()
  fileMenuOpen.value = !fileMenuOpen.value
}

const handleTitlebarMouseDown = (e) => {
  if (e.target.closest('.control-btn')) return
  if (isMaximized.value) return
  
  isDragging.value = true
  dragStartX.value = e.clientX
  dragStartY.value = e.clientY
  
  const rect = windowRef.value.getBoundingClientRect()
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

const handleNew = () => {
  if (isModified.value) {
    if (confirm('是否保存对 ' + fileName.value + ' 的更改？')) {
      handleSave()
    }
  }
  fileName.value = '未命名'
  fileContent.value = ''
  isModified.value = false
  fileMenuOpen.value = false
}

const handleSave = () => {
  emit('save', {
    id: props.fileData?.id,
    name: fileName.value,
    content: fileContent.value
  })
  isModified.value = false
  fileMenuOpen.value = false
}

const handleSaveAs = () => {
  const newName = prompt('输入文件名:', fileName.value)
  if (newName) {
    fileName.value = newName
    handleSave()
  }
  fileMenuOpen.value = false
}

const handleOpen = () => {
  fileMenuOpen.value = false
}

const handlePageSetup = () => {
  fileMenuOpen.value = false
}

const handlePrint = () => {
  fileMenuOpen.value = false
}

const handleDocumentClick = () => {
  fileMenuOpen.value = false
}

onMounted(() => {
  windowStartX.value = (window.innerWidth - 600) / 2
  windowStartY.value = (window.innerHeight - 400) / 2 - 50
  
  document.addEventListener('click', handleDocumentClick)
})

onUnmounted(() => {
  document.removeEventListener('mousemove', handleMouseMove)
  document.removeEventListener('mouseup', handleMouseUp)
  document.removeEventListener('click', handleDocumentClick)
})
</script>

<style scoped>
.notepad-window {
  display: flex;
  flex-direction: column;
  background: #f0f0f0;
  border: 1px solid #0078d7;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.window-titlebar {
  height: 30px;
  background: #0078d7;
  display: flex;
  align-items: center;
  padding: 0 4px;
  cursor: default;
}

.titlebar-icon {
  width: 16px;
  height: 16px;
  margin-right: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.titlebar-title {
  flex: 1;
  color: white;
  font-size: 12px;
  font-weight: 500;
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
  height: 30px;
  border: none;
  background: transparent;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  transition: background 0.1s;
}

.control-btn:hover {
  background: rgba(255, 255, 255, 0.1);
}

.control-btn.close:hover {
  background: #e81123;
}

.control-btn svg {
  opacity: 0.8;
}

.window-menubar {
  height: 24px;
  background: #f0f0f0;
  border-bottom: 1px solid #d0d0d0;
  display: flex;
  align-items: center;
  padding: 0 4px;
  gap: 4px;
}

.window-menubar .menu-item {
  padding: 2px 8px;
  font-size: 12px;
  color: #333;
  cursor: pointer;
  border-radius: 2px;
  position: relative;
}

.window-menubar .menu-item:hover {
  background: #e5e5e5;
}

.dropdown-menu {
  position: absolute;
  top: 100%;
  left: 0;
  min-width: 180px;
  background: #f5f5f5;
  border: 1px solid #999;
  box-shadow: 2px 2px 4px rgba(0, 0, 0, 0.2);
  z-index: 1000;
  padding: 2px 0;
}

.dropdown-item {
  padding: 4px 24px;
  font-size: 12px;
  color: #333;
  cursor: pointer;
}

.dropdown-item:hover {
  background: #0078d7;
  color: white;
}

.dropdown-divider {
  height: 1px;
  background: #d0d0d0;
  margin: 2px 4px;
}

.window-content {
  flex: 1;
  display: flex;
  overflow: hidden;
  background: white;
}

.notepad-textarea {
  flex: 1;
  border: none;
  outline: none;
  resize: none;
  padding: 4px;
  font-family: Consolas, 'Courier New', monospace;
  font-size: 14px;
  line-height: 1.5;
  color: #333;
  background: white;
}

.notepad-textarea::placeholder {
  color: #999;
}

.window-statusbar {
  height: 22px;
  background: #f0f0f0;
  border-top: 1px solid #d0d0d0;
  display: flex;
  align-items: center;
  padding: 0 8px;
  font-size: 11px;
  color: #666;
}

.statusbar-item {
  padding: 0 8px;
}

.statusbar-divider {
  width: 1px;
  height: 16px;
  background: #d0d0d0;
  margin: 0 4px;
}
</style>
