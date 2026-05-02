<template>
  <div class="file-explorer" ref="explorerRef">
    <div class="window-titlebar" @mousedown="handleTitlebarMouseDown">
      <div class="titlebar-icon">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="#ffc83d">
          <path d="M10 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V8c0-1.1-.9-2-2-2h-8l-2-2z"/>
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
    
    <div class="explorer-toolbar">
      <div class="nav-buttons">
        <button class="nav-btn" @click="goBack" :disabled="!canGoBack">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M20 11H7.83l5.59-5.59L12 4l-8 8 8 8 1.41-1.41L7.83 13H20v-2z"/>
          </svg>
        </button>
        <button class="nav-btn" @click="goForward" :disabled="!canGoForward">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M12 4l-1.41 1.41L16.17 11H4v2h12.17l-5.58 5.59L12 20l8-8z"/>
          </svg>
        </button>
        <button class="nav-btn" @click="goUp">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M10 20v-6h4v6h5v-8h3L12 3 2 12h3v8z"/>
          </svg>
        </button>
      </div>
      
      <div class="address-bar">
        <div class="address-path">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="#666" class="path-icon">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z"/>
          </svg>
          <span class="path-segments">
            <template v-for="(segment, index) in pathSegments" :key="index">
              <span v-if="index > 0" class="path-separator"> › </span>
              <span class="path-segment" @click="navigateToSegment(index)">{{ segment }}</span>
            </template>
          </span>
        </div>
      </div>
      
      <div class="search-box">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="#666" class="search-icon">
          <path d="M15.5 14h-.79l-.28-.27C15.41 12.59 16 11.11 16 9.5 16 5.91 13.09 3 9.5 3S3 5.91 3 9.5 5.91 16 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z"/>
        </svg>
        <input type="text" class="search-input" placeholder="搜索" v-model="searchQuery" />
      </div>
      
      <button class="terminal-btn" @click="openTerminalHere" title="在此处打开命令行">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
          <path d="M20 4H4c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 14H4V8h16v10zm-8-2h6v-2h-6v2zm-4-4l4 3-4 3v-6z"/>
        </svg>
      </button>
    </div>
    
    <div class="explorer-content">
      <div class="explorer-sidebar">
        <div class="sidebar-section">
          <div class="section-title">快速访问</div>
          <div class="sidebar-item" :class="{ active: currentPath === 'C:\\Users\\' }" @click="navigateTo('C:\\Users\\')">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="#60a5fa">
              <path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/>
            </svg>
            <span>桌面</span>
          </div>
          <div class="sidebar-item" :class="{ active: currentPath === 'C:\\Users\\Downloads' }" @click="navigateTo('C:\\Users\\Downloads')">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="#4ade80">
              <path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/>
            </svg>
            <span>下载</span>
          </div>
          <div class="sidebar-item" :class="{ active: currentPath === 'C:\\Users\\Documents' }" @click="navigateTo('C:\\Users\\Documents')">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="#60a5fa">
              <path d="M14 2H6c-1.1 0-1.99.9-1.99 2L4 20c0 1.1.89 2 1.99 2H18c1.1 0 2-.9 2-2V8l-6-6zm2 16H8v-2h8v2zm0-4H8v-2h8v2zm-3-5V3.5L18.5 9H13z"/>
            </svg>
            <span>文档</span>
          </div>
          <div class="sidebar-item" :class="{ active: currentPath === 'C:\\Users\\Pictures' }" @click="navigateTo('C:\\Users\\Pictures')">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="#f472b6">
              <path d="M21 19V5c0-1.1-.9-2-2-2H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2zM8.5 13.5l2.5 3.01L14.5 12l4.5 6H5l3.5-4.5z"/>
            </svg>
            <span>图片</span>
          </div>
          <div class="sidebar-item" :class="{ active: currentPath === 'C:\\Users\\Videos' }" @click="navigateTo('C:\\Users\\Videos')">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="#f87171">
              <path d="M18 4l2 4h-3l-2-4h-2l2 4h-3l-2-4H8l2 4H7L5 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V4h-4z"/>
            </svg>
            <span>视频</span>
          </div>
        </div>
        
        <div class="sidebar-section">
          <div class="section-title">此电脑</div>
          <div class="sidebar-item" :class="{ active: currentPath === 'C:\\' }" @click="navigateTo('C:\\')">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="#60a5fa">
              <path d="M20 18c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2H4c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2H0v2h24v-2h-4zM4 6h16v10H4V6z"/>
            </svg>
            <span>本地磁盘 (C:)</span>
          </div>
        </div>
        
        <div class="sidebar-section">
          <div class="section-title">网络</div>
          <div class="sidebar-item">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="#9ca3af">
              <path d="M1 9l2 2c4.97-4.97 13.03-4.97 18 0l2-2C16.93 2.93 7.08 2.93 1 9zm8 8l3 3 3-3c-1.65-1.66-4.34-1.66-6 0zm-4-4l2 2c2.76-2.76 7.24-2.76 10 0l2-2C15.14 9.14 8.87 9.14 5 13z"/>
            </svg>
            <span>网络</span>
          </div>
        </div>
      </div>
      
      <div class="explorer-main">
        <div class="file-list" v-if="currentItems.length > 0">
          <div 
            v-for="(item, index) in filteredItems" 
            :key="index"
            class="file-item"
            :class="{ selected: selectedIndex === index }"
            @click="selectItem(index)"
            @dblclick="openItem(item)"
          >
            <div class="file-icon">
              <component :is="getIconComponent(item.type)" />
            </div>
            <div class="file-name" :title="item.name">{{ item.name }}</div>
            <div class="file-date" v-if="item.modified">{{ formatDate(item.modified) }}</div>
            <div class="file-type" v-if="item.type">{{ getFileTypeLabel(item.type) }}</div>
            <div class="file-size" v-if="item.size">{{ formatFileSize(item.size) }}</div>
          </div>
        </div>
        
        <div class="empty-folder" v-else>
          <svg width="64" height="64" viewBox="0 0 24 24" fill="#ccc">
            <path d="M10 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V8c0-1.1-.9-2-2-2h-8l-2-2z"/>
          </svg>
          <div class="empty-text">此文件夹为空</div>
        </div>
      </div>
    </div>
    
    <div class="explorer-statusbar">
      <div class="statusbar-left">
        <span v-if="selectedIndex !== -1">{{ currentItems[selectedIndex]?.name }}</span>
        <span v-else>{{ filteredItems.length }} 项</span>
      </div>
      <div class="statusbar-right">
        <span v-if="selectedIndex !== -1 && currentItems[selectedIndex]?.size">
          {{ formatFileSize(currentItems[selectedIndex].size) }}
        </span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch, h, onMounted, onUnmounted } from 'vue'

const props = defineProps({
  initialPath: {
    type: String,
    default: 'C:\\'
  },
  desktopIcons: {
    type: Array,
    default: () => []
  }
})

const emit = defineEmits(['close', 'openFile', 'openTerminal'])

const explorerRef = ref(null)
const isMaximized = ref(false)
const isDragging = ref(false)
const dragStartX = ref(0)
const dragStartY = ref(0)
const windowStartX = ref(0)
const windowStartY = ref(0)

const currentPath = ref(props.initialPath)
const history = ref([props.initialPath])
const historyIndex = ref(0)
const selectedIndex = ref(-1)
const searchQuery = ref('')

const canGoBack = computed(() => historyIndex.value > 0)
const canGoForward = computed(() => historyIndex.value < history.value.length - 1)

const pathSegments = computed(() => {
  const segments = currentPath.value.split('\\').filter(s => s)
  if (currentPath.value.startsWith('C:')) {
    segments.unshift('此电脑')
  }
  return segments
})

const fileSystem = ref({
  'C:\\': {
    type: 'drive',
    name: '本地磁盘 (C:)',
    children: {
      'Users': {
        type: 'folder',
        name: 'Users',
        modified: '2024-01-01',
        children: {
          '桌面': {
            type: 'folder',
            name: '桌面',
            modified: '2024-01-15',
            children: {}
          },
          '下载': {
            type: 'folder',
            name: '下载',
            modified: '2024-01-10',
            children: {}
          },
          '文档': {
            type: 'folder',
            name: '文档',
            modified: '2024-01-12',
            children: {
              '工作文档': {
                type: 'folder',
                name: '工作文档',
                modified: '2024-01-11',
                children: {}
              },
              '个人文档': {
                type: 'folder',
                name: '个人文档',
                modified: '2024-01-10',
                children: {}
              },
              'readme.txt': {
                type: 'txt',
                name: 'readme.txt',
                size: 1024,
                modified: '2024-01-05'
              }
            }
          },
          '图片': {
            type: 'folder',
            name: '图片',
            modified: '2024-01-08',
            children: {
              '风景照片': {
                type: 'folder',
                name: '风景照片',
                modified: '2024-01-07',
                children: {}
              },
              '壁纸': {
                type: 'folder',
                name: '壁纸',
                modified: '2024-01-06',
                children: {}
              }
            }
          },
          '视频': {
            type: 'folder',
            name: '视频',
            modified: '2024-01-05',
            children: {
              '项目视频': {
                type: 'folder',
                name: '项目视频',
                modified: '2024-01-04',
                children: {}
              }
            }
          }
        }
      },
      'Program Files': {
        type: 'folder',
        name: 'Program Files',
        modified: '2023-12-20',
        children: {}
      },
      'Windows': {
        type: 'folder',
        name: 'Windows',
        modified: '2023-12-15',
        children: {}
      }
    }
  }
})

const currentItems = computed(() => {
  const path = currentPath.value
  const segments = path.split('\\').filter(s => s)
  
  if (path === 'C:\\Users\\桌面' || 
      (segments.length >= 3 && segments[0] === 'C:' && segments[1] === 'Users' && (segments[2] === '桌面' || segments[2] === 'Desktop'))) {
    const desktopFiles = props.desktopIcons.filter(icon => 
      icon.type !== 'system' || icon.id === 'documents'
    ).map(icon => ({
      ...icon,
      isDesktopIcon: true,
      modified: icon.createdAt || new Date().toISOString().split('T')[0],
      type: icon.type || 'file'
    }))
    return desktopFiles
  }
  
  let current = fileSystem.value
  
  if (segments.length === 0 || path === 'C:\\') {
    if (current['C:\\']?.children) {
      return Object.values(current['C:\\'].children).map(item => ({
        ...item,
        ...item.children ? {} : {}
      }))
    }
    return []
  }
  
  if (segments[0] === 'C:') {
    current = current['C:\\']?.children
  } else {
    return []
  }
  
  for (let i = 1; i < segments.length; i++) {
    const segment = segments[i]
    if (current && current[segment]) {
      current = current[segment].children
    } else {
      return []
    }
  }
  
  if (current) {
    return Object.values(current).map(item => ({
      ...item
    }))
  }
  
  return []
})

const filteredItems = computed(() => {
  if (!searchQuery.value) {
    return currentItems.value
  }
  return currentItems.value.filter(item => 
    item.name.toLowerCase().includes(searchQuery.value.toLowerCase())
  )
})

const windowTitle = computed(() => {
  return currentPath.value
})

const getIconComponent = (type) => {
  const iconMap = {
    folder: () => h('svg', { width: 48, height: 48, viewBox: '0 0 24 24', fill: '#ffc83d' }, [
      h('path', { d: 'M10 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V8c0-1.1-.9-2-2-2h-8l-2-2z' })
    ]),
    txt: () => h('svg', { width: 48, height: 48, viewBox: '0 0 24 24', fill: '#60a5fa' }, [
      h('path', { d: 'M14 2H6c-1.1 0-1.99.9-1.99 2L4 20c0 1.1.89 2 1.99 2H18c1.1 0 2-.9 2-2V8l-6-6zm2 16H8v-2h8v2zm0-4H8v-2h8v2zm-3-5V3.5L18.5 9H13z' })
    ]),
    image: () => h('svg', { width: 48, height: 48, viewBox: '0 0 24 24', fill: '#f472b6' }, [
      h('path', { d: 'M21 19V5c0-1.1-.9-2-2-2H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2zM8.5 13.5l2.5 3.01L14.5 12l4.5 6H5l3.5-4.5z' })
    ]),
    video: () => h('svg', { width: 48, height: 48, viewBox: '0 0 24 24', fill: '#f87171' }, [
      h('path', { d: 'M18 4l2 4h-3l-2-4h-2l2 4h-3l-2-4H8l2 4H7L5 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V4h-4z' })
    ]),
    drive: () => h('svg', { width: 48, height: 48, viewBox: '0 0 24 24', fill: '#60a5fa' }, [
      h('path', { d: 'M20 18c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2H4c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2H0v2h24v-2h-4zM4 6h16v10H4V6z' })
    ])
  }
  return iconMap[type] || iconMap.txt
}

const getFileTypeLabel = (type) => {
  const labelMap = {
    folder: '文件夹',
    txt: '文本文档',
    image: '图像文件',
    video: '视频文件',
    drive: '本地磁盘'
  }
  return labelMap[type] || '文件'
}

const handleTitlebarMouseDown = (e) => {
  if (e.target.closest('.control-btn')) return
  if (isMaximized.value) return
  
  isDragging.value = true
  dragStartX.value = e.clientX
  dragStartY.value = e.clientY
  
  const rect = explorerRef.value.getBoundingClientRect()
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

const openTerminalHere = () => {
  emit('openTerminal', currentPath.value)
}

const goBack = () => {
  if (canGoBack.value) {
    historyIndex.value--
    currentPath.value = history.value[historyIndex.value]
    selectedIndex.value = -1
  }
}

const goForward = () => {
  if (canGoForward.value) {
    historyIndex.value++
    currentPath.value = history.value[historyIndex.value]
    selectedIndex.value = -1
  }
}

const goUp = () => {
  const segments = currentPath.value.split('\\').filter(s => s)
  if (segments.length > 0) {
    segments.pop()
    if (segments.length === 0) {
      navigateTo('C:\\')
    } else {
      navigateTo(segments.join('\\') + '\\')
    }
  }
}

const navigateTo = (path) => {
  if (currentPath.value === path) return
  
  history.value = history.value.slice(0, historyIndex.value + 1)
  history.value.push(path)
  historyIndex.value = history.value.length - 1
  
  currentPath.value = path
  selectedIndex.value = -1
}

const navigateToSegment = (index) => {
  if (index === 0) {
    navigateTo('C:\\')
  } else {
    const segments = currentPath.value.split('\\').filter(s => s)
    const newSegments = segments.slice(0, index)
    if (newSegments.length > 0) {
      navigateTo(newSegments.join('\\') + '\\')
    }
  }
}

const selectItem = (index) => {
  selectedIndex.value = index
}

const openItem = (item) => {
  if (item.type === 'folder') {
    if (item.isDesktopIcon && item.id === 'documents') {
      navigateTo('C:\\Users\\文档')
    } else if (item.isDesktopIcon) {
      return
    } else {
      let newPath = currentPath.value
      if (!newPath.endsWith('\\')) {
        newPath += '\\'
      }
      newPath += item.name + '\\'
      navigateTo(newPath)
    }
  } else {
    emit('openFile', {
      ...item,
      id: item.id || `file-${Date.now()}`
    })
  }
}

const formatDate = (dateStr) => {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  return date.toLocaleDateString('zh-CN', { year: 'numeric', month: '2-digit', day: '2-digit' })
}

const formatFileSize = (bytes) => {
  if (bytes === 0) return '0 B'
  const k = 1024
  const sizes = ['B', 'KB', 'MB', 'GB']
  const i = Math.floor(Math.log(bytes) / Math.log(k))
  return parseFloat((bytes / Math.pow(k, i)).toFixed(1)) + ' ' + sizes[i]
}

watch(() => props.initialPath, (newPath) => {
  currentPath.value = newPath
  history.value = [newPath]
  historyIndex.value = 0
  selectedIndex.value = -1
}, { immediate: true })

onMounted(() => {
  windowStartX.value = (window.innerWidth - 900) / 2
  windowStartY.value = (window.innerHeight - 600) / 2 - 50
})

onUnmounted(() => {
  document.removeEventListener('mousemove', handleMouseMove)
  document.removeEventListener('mouseup', handleMouseUp)
})
</script>

<style scoped>
.file-explorer {
  position: fixed;
  display: flex;
  flex-direction: column;
  background: #fff;
  border: 1px solid #ccc;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  z-index: 1000;
  width: 900px;
  height: 600px;
}

.file-explorer {
  left: v-bind('windowStartX + "px"');
  top: v-bind('windowStartY + "px"');
}

.window-titlebar {
  height: 30px;
  background: #fff;
  border-bottom: 1px solid #e0e0e0;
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
  color: #333;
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

.explorer-toolbar {
  height: 48px;
  background: #f3f3f3;
  border-bottom: 1px solid #e0e0e0;
  display: flex;
  align-items: center;
  padding: 0 12px;
  gap: 8px;
}

.nav-buttons {
  display: flex;
  gap: 4px;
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
}

.address-path {
  display: flex;
  align-items: center;
  gap: 4px;
  flex: 1;
}

.path-icon {
  flex-shrink: 0;
}

.path-segments {
  display: flex;
  align-items: center;
  overflow: hidden;
}

.path-segment {
  font-size: 13px;
  color: #333;
  padding: 2px 4px;
  border-radius: 2px;
  cursor: pointer;
  white-space: nowrap;
}

.path-segment:hover {
  background: #e5e5e5;
}

.path-separator {
  font-size: 12px;
  color: #999;
}

.search-box {
  width: 250px;
  height: 32px;
  background: #fff;
  border: 1px solid #ccc;
  border-radius: 4px;
  display: flex;
  align-items: center;
  padding: 0 8px;
  gap: 6px;
}

.search-icon {
  flex-shrink: 0;
}

.search-input {
  flex: 1;
  border: none;
  outline: none;
  font-size: 13px;
  color: #333;
  background: transparent;
}

.search-input::placeholder {
  color: #999;
}

.terminal-btn {
  width: 32px;
  height: 32px;
  border: 1px solid #ccc;
  background: #fff;
  border-radius: 4px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #666;
  transition: all 0.1s;
}

.terminal-btn:hover {
  background: #f3f3f3;
  border-color: #999;
  color: #333;
}

.explorer-content {
  flex: 1;
  display: flex;
  overflow: hidden;
}

.explorer-sidebar {
  width: 200px;
  background: #f3f3f3;
  border-right: 1px solid #e0e0e0;
  padding: 8px 0;
  overflow-y: auto;
}

.sidebar-section {
  margin-bottom: 16px;
}

.section-title {
  font-size: 11px;
  font-weight: 600;
  color: #666;
  padding: 4px 12px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.sidebar-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 6px 12px;
  cursor: pointer;
  color: #333;
  font-size: 13px;
  transition: background 0.1s;
}

.sidebar-item:hover {
  background: #e5e5e5;
}

.sidebar-item.active {
  background: #e5e5e5;
}

.explorer-main {
  flex: 1;
  overflow-y: auto;
  padding: 8px;
  background: #fff;
}

.file-list {
  display: flex;
  flex-direction: column;
}

.file-item {
  display: grid;
  grid-template-columns: 48px 1fr 120px 100px 80px;
  align-items: center;
  padding: 4px 8px;
  cursor: pointer;
  border-radius: 2px;
  gap: 8px;
}

.file-item:hover {
  background: #f5f5f5;
}

.file-item.selected {
  background: #cce8ff;
}

.file-icon {
  width: 48px;
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.file-name {
  font-size: 13px;
  color: #333;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.file-date, .file-type, .file-size {
  font-size: 12px;
  color: #666;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.empty-folder {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100%;
  gap: 16px;
}

.empty-text {
  font-size: 14px;
  color: #999;
}

.explorer-statusbar {
  height: 24px;
  background: #f3f3f3;
  border-top: 1px solid #e0e0e0;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 12px;
  font-size: 12px;
  color: #666;
}

.statusbar-left, .statusbar-right {
  display: flex;
  align-items: center;
  gap: 8px;
}
</style>
