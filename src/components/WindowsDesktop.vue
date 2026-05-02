<template>
  <div class="windows-desktop" @contextmenu.prevent="handleDesktopRightClick" @click="handleDesktopClick"
    @dragenter.prevent="handleDragEnter" @dragover.prevent="handleDragOver" 
    @dragleave.prevent="handleDragLeave" @drop.prevent="handleDrop"
    :class="{ 'drag-over': isDragOver }">
    <div class="desktop-wallpaper" :style="{ backgroundImage: wallpaper ? `url(${wallpaper})` : undefined }"></div>
    <div v-if="isDragOver" class="drag-overlay">
      <div class="drag-icon">
        <svg width="64" height="64" viewBox="0 0 24 24" fill="#60a5fa">
          <path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM14 13v4h-4v-4H7l5-5 5 5h-3z"/>
        </svg>
      </div>
      <div class="drag-text">释放文件以上传</div>
    </div>
    
    <div class="desktop-icons" ref="desktopIconsRef">
      <DesktopIcon 
        v-for="icon in desktopIcons" 
        :key="icon.id"
        :icon="icon"
        @select="handleIconSelect"
        @open="handleIconOpen"
        @contextmenu="handleIconRightClick"
        @dragend="handleIconDragEnd"
      />
    </div>
    
    <ContextMenu 
      v-if="contextMenu.visible"
      :menu-items="contextMenu.items"
      :position="contextMenu.position"
      @close="closeContextMenu"
      @action="handleContextMenuAction"
    />
    
    <Notepad 
      v-if="notepadVisible"
      :file-data="editingFile"
      @close="handleNotepadClose"
      @save="handleNotepadSave"
    />
    
    <ImageViewer 
      v-if="imageViewerVisible"
      :file-data="viewingImage"
      @close="handleImageViewerClose"
    />
    
    <VideoPlayer 
      v-if="videoPlayerVisible"
      :file-data="viewingVideo"
      @close="handleVideoPlayerClose"
    />
    
    <SettingsPanel 
      v-if="settingsVisible"
      :current-wallpaper="wallpaper"
      @close="handleSettingsClose"
      @apply-wallpaper="handleApplyWallpaper"
    />
    
    <FileExplorer 
      v-if="fileExplorerVisible"
      :initial-path="explorerPath"
      :desktop-icons="desktopIcons"
      @close="handleFileExplorerClose"
      @open-file="handleExplorerOpenFile"
      @open-terminal="handleOpenTerminalFromExplorer"
    />
    
    <Browser 
      v-if="browserVisible"
      @close="handleBrowserClose"
    />
    
    <Terminal 
      v-if="terminalVisible"
      :initial-path="terminalInitialPath"
      @close="handleTerminalClose"
    />
    
    <WeatherPanel 
      v-if="weatherVisible"
      @close="handleWeatherClose"
    />
    
    <div class="taskbar">
      <div class="taskbar-left">
        <button class="start-btn" @click.stop="toggleStartMenu">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor">
            <path d="M3,3 L11,2.1 L11,11 L3,11 L3,3 Z M11,10.5 L21,9.3 L21,1 L11,2.25 L11,10.5 Z M3,21 L11,21.9 L11,13 L3,12.9 L3,21 Z M11,13.5 L21,14.7 L21,23 L11,21.75 L11,13.5 Z"/>
          </svg>
        </button>
        <div class="search-box">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" class="search-icon">
            <path d="M15.5 14h-.79l-.28-.27C15.41 12.59 16 11.11 16 9.5 16 5.91 13.09 3 9.5 3S3 5.91 3 9.5 5.91 16 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z"/>
          </svg>
          <span class="search-text">在此处输入以搜索</span>
        </div>
      </div>
      
      <div class="taskbar-middle">
        <div 
          v-for="win in openWindows" 
          :key="win.id"
          class="taskbar-item"
          :class="{ active: activeWindow === win.id }"
          @click="toggleWindow(win)"
        >
          <component :is="win.iconComponent" />
          <div class="taskbar-item-title">{{ win.title }}</div>
        </div>
      </div>
      
      <div class="taskbar-right">
        <div class="system-tray">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/>
          </svg>
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M1 9l2 2c4.97-4.97 13.03-4.97 18 0l2-2C16.93 2.93 7.08 2.93 1 9zm8 8l3 3 3-3c-1.65-1.66-4.34-1.66-6 0zm-4-4l2 2c2.76-2.76 7.24-2.76 10 0l2-2C15.14 9.14 8.87 9.14 5 13z"/>
          </svg>
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M17.66 11.2C17.43 10.9 17.15 10.64 16.89 10.38C16.22 9.78 15.46 9.35 14.82 8.72C13.33 7.26 13 4.85 13.95 3C13 3.23 12.17 3.75 11.46 4.32C8.87 6.4 7.85 10.07 9.07 13.22C9.11 13.32 9.15 13.42 9.15 13.55C9.15 13.77 9 13.97 8.8 14.05C8.57 14.15 8.33 14.09 8.14 13.93C8.08 13.88 8.04 13.83 8 13.76C6.87 12.33 6.69 10.28 7.45 8.64C5.78 10 4.87 12.3 5 14.47C5.06 14.97 5.12 15.47 5.29 15.97C5.43 16.57 5.7 17.17 6 17.7C7.08 19.43 8.95 20.67 10.96 20.92C13.1 21.19 15.39 20.8 17.03 19.32C18.86 17.66 19.5 15 18.56 12.72L18.43 12.46C18.22 12 17.66 11.2 17.66 11.2Z"/>
          </svg>
        </div>
        <div class="taskbar-clock">
          <div class="clock-time">{{ currentTime }}</div>
          <div class="clock-date">{{ currentDate }}</div>
        </div>
      </div>
    </div>
    
    <div class="start-menu" v-if="showStartMenu" @click.stop>
      <div class="start-menu-left">
        <div class="start-menu-section">
          <div class="section-title">常用</div>
          <div class="start-item" @click="openBrowser">
            <div class="start-item-icon">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="#60a5fa">
                <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z"/>
              </svg>
            </div>
            <div class="start-item-text">浏览器</div>
          </div>
          <div class="start-item" @click="openFileExplorer('C:\\')">
            <div class="start-item-icon">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="#ffc83d">
                <path d="M10 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V8c0-1.1-.9-2-2-2h-8l-2-2z"/>
              </svg>
            </div>
            <div class="start-item-text">文件资源管理器</div>
          </div>
          <div class="start-item" @click="openNotepad">
            <div class="start-item-icon">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="#60a5fa">
                <path d="M14 2H6c-1.1 0-1.99.9-1.99 2L4 20c0 1.1.89 2 1.99 2H18c1.1 0 2-.9 2-2V8l-6-6zm2 16H8v-2h8v2zm0-4H8v-2h8v2zm-3-5V3.5L18.5 9H13z"/>
              </svg>
            </div>
            <div class="start-item-text">记事本</div>
          </div>
          <div class="start-item" @click="openTerminal">
            <div class="start-item-icon">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="#4ade80">
                <path d="M20 4H4c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 14H4V8h16v10zm-8-2h6v-2h-6v2zm-4-4l4 3-4 3v-6z"/>
              </svg>
            </div>
            <div class="start-item-text">命令提示符</div>
          </div>
        </div>
        <div class="start-menu-section">
          <div class="section-title">生活</div>
          <div class="start-item" @click="openWeather">
            <div class="start-item-icon">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="#f472b6">
                <path d="M6.76 4.84l-1.8-1.79-1.41 1.41 1.79 1.79 1.42-1.41zM4 10.5H1v2h3v-2zm9-9.95h-2V3.5h2V.55zm7.45 3.91l-1.41-1.41-1.79 1.79 1.41 1.41 1.79-1.79zm-3.21 13.7l1.79 1.8 1.41-1.41-1.8-1.79-1.4 1.4zM20 10.5v2h3v-2h-3zm-8-5c-3.31 0-6 2.69-6 6s2.69 6 6 6 6-2.69 6-6-2.69-6-6-6zm-1 16.95h2V19.5h-2v2.95zm-7.45-3.91l1.41 1.41 1.79-1.8-1.41-1.41-1.79 1.8z"/>
              </svg>
            </div>
            <div class="start-item-text">天气</div>
          </div>
        </div>
      </div>
      <div class="start-menu-right">
        <div class="start-menu-tiles">
          <div class="tile-group">
            <div class="tile tile-blue" @click="openBrowser">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="white">
                <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z"/>
              </svg>
              <span>浏览器</span>
            </div>
            <div class="tile tile-yellow" @click="openFileExplorer('C:\\')">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="white">
                <path d="M10 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V8c0-1.1-.9-2-2-2h-8l-2-2z"/>
              </svg>
              <span>文件</span>
            </div>
          </div>
          <div class="tile-group">
            <div class="tile tile-green" @click="openTerminal">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="white">
                <path d="M20 4H4c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 14H4V8h16v10zm-8-2h6v-2h-6v2zm-4-4l4 3-4 3v-6z"/>
              </svg>
              <span>终端</span>
            </div>
            <div class="tile tile-pink" @click="openWeather">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="white">
                <path d="M6.76 4.84l-1.8-1.79-1.41 1.41 1.79 1.79 1.42-1.41zM4 10.5H1v2h3v-2zm9-9.95h-2V3.5h2V.55zm7.45 3.91l-1.41-1.41-1.79 1.79 1.41 1.41 1.79-1.79zm-3.21 13.7l1.79 1.8 1.41-1.41-1.8-1.79-1.4 1.4zM20 10.5v2h3v-2h-3zm-8-5c-3.31 0-6 2.69-6 6s2.69 6 6 6 6-2.69 6-6-2.69-6-6-6zm-1 16.95h2V19.5h-2v2.95zm-7.45-3.91l1.41 1.41 1.79-1.8-1.41-1.41-1.79 1.8z"/>
              </svg>
              <span>天气</span>
            </div>
          </div>
        </div>
      </div>
      <div class="start-menu-footer">
        <div class="user-info">
          <div class="user-avatar-small">
            <svg width="32" height="32" viewBox="0 0 120 120">
              <circle cx="60" cy="60" r="60" fill="#333"/>
              <circle cx="60" cy="45" r="25" fill="#666"/>
              <ellipse cx="60" cy="95" rx="35" ry="25" fill="#666"/>
            </svg>
          </div>
          <div class="user-name">{{ user?.username || '用户' }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, onUnmounted, nextTick, watch } from 'vue'
import DesktopIcon from './DesktopIcon.vue'
import ContextMenu from './ContextMenu.vue'
import Notepad from './Notepad.vue'
import ImageViewer from './ImageViewer.vue'
import VideoPlayer from './VideoPlayer.vue'
import SettingsPanel from './SettingsPanel.vue'
import FileExplorer from './FileExplorer.vue'
import Browser from './Browser.vue'
import Terminal from './Terminal.vue'
import WeatherPanel from './WeatherPanel.vue'
import api from '../api'

const props = defineProps({
  user: {
    type: Object,
    default: null
  }
})



const desktopIconsRef = ref(null)
const currentTime = ref('')
const currentDate = ref('')
const showStartMenu = ref(false)
const contextMenu = reactive({
  visible: false,
  position: { x: 0, y: 0 },
  items: [],
  target: null
})

const desktopIcons = ref([])
const openWindows = ref([])
const activeWindow = ref(null)
const notepadVisible = ref(false)
const editingFile = ref(null)
const selectedIconId = ref(null)

const isDragOver = ref(false)
const imageViewerVisible = ref(false)
const viewingImage = ref(null)
const videoPlayerVisible = ref(false)
const viewingVideo = ref(null)
const settingsVisible = ref(false)
const wallpaper = ref(null)
const fileExplorerVisible = ref(false)
const explorerPath = ref('C:\\')
const browserVisible = ref(false)
const terminalVisible = ref(false)
const terminalInitialPath = ref(null)
const weatherVisible = ref(false)

let timeInterval = null
let iconIdCounter = 1
let fileIdCounter = 1

const defaultIcons = [
  { id: 'recycle', name: '回收站', type: 'system', icon: 'recycle', x: 30, y: 30 },
  { id: 'this-pc', name: '此电脑', type: 'system', icon: 'pc', x: 30, y: 130 },
  { id: 'documents', name: '文档', type: 'folder', icon: 'folder', x: 30, y: 230 },
  { id: 'browser', name: '浏览器', type: 'browser', icon: 'browser', x: 30, y: 330 },
  { id: 'terminal', name: '命令提示符', type: 'terminal', icon: 'terminal', x: 30, y: 430 }
]

const desktopMenuItems = [
  { id: 'view', label: '查看', submenu: true },
  { id: 'sort', label: '排序方式', submenu: true },
  { id: 'refresh', label: '刷新' },
  { divider: true },
  { id: 'paste', label: '粘贴', disabled: true },
  { id: 'paste-shortcut', label: '粘贴快捷方式', disabled: true },
  { divider: true },
  { id: 'new', label: '新建', submenu: true, children: [
    { id: 'new-folder', label: '文件夹' },
    { id: 'new-txt', label: '文本文档' },
    { divider: true },
    { id: 'new-bmp', label: '位图图像' }
  ]},
  { divider: true },
  { id: 'display', label: '显示设置' },
  { id: 'personalize', label: '个性化' }
]

const iconMenuItems = [
  { id: 'open', label: '打开' },
  { divider: true },
  { id: 'cut', label: '剪切' },
  { id: 'copy', label: '复制' },
  { id: 'create-shortcut', label: '创建快捷方式' },
  { id: 'delete', label: '删除' },
  { divider: true },
  { id: 'rename', label: '重命名' },
  { id: 'properties', label: '属性' }
]

const updateTime = () => {
  const now = new Date()
  currentTime.value = now.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
  currentDate.value = now.toLocaleDateString('zh-CN', { year: 'numeric', month: '2-digit', day: '2-digit' })
}

const toggleStartMenu = () => {
  showStartMenu.value = !showStartMenu.value
  closeContextMenu()
}

const handleDesktopClick = () => {
  showStartMenu.value = false
  closeContextMenu()
  selectedIconId.value = null
}

const handleDesktopRightClick = (e) => {
  showStartMenu.value = false
  contextMenu.visible = true
  contextMenu.position = { x: e.clientX, y: e.clientY }
  contextMenu.items = desktopMenuItems
  contextMenu.target = null
}

const handleIconSelect = (icon) => {
  selectedIconId.value = icon.id
}

const handleIconOpen = (icon) => {
  if (icon.type === 'txt' || icon.type === 'file') {
    openNotepadWithFile(icon)
  } else if (icon.type === 'image') {
    openImageViewer(icon)
  } else if (icon.type === 'video') {
    openVideoPlayer(icon)
  } else if (icon.type === 'system' && icon.id === 'recycle') {
    console.log('打开回收站')
  } else if (icon.type === 'system' && icon.id === 'this-pc') {
    openFileExplorer('C:\\')
  } else if (icon.type === 'folder') {
    openFileExplorer(icon.path || 'C:\\')
  } else if (icon.type === 'browser') {
    openBrowser()
  } else if (icon.type === 'terminal') {
    openTerminal()
  }
}

const handleIconRightClick = (e, icon) => {
  e.stopPropagation()
  selectedIconId.value = icon.id
  contextMenu.visible = true
  contextMenu.position = { x: e.clientX, y: e.clientY }
  contextMenu.items = iconMenuItems
  contextMenu.target = icon
}

const handleIconDragEnd = (icon, x, y) => {
  const targetIcon = desktopIcons.value.find(i => i.id === icon.id)
  if (targetIcon) {
    targetIcon.x = x
    targetIcon.y = y
  }
  saveUserState()
}

const closeContextMenu = () => {
  contextMenu.visible = false
  contextMenu.target = null
}

const handleContextMenuAction = (action) => {
  closeContextMenu()
  
  switch (action) {
    case 'new-txt':
      createNewTxtFile()
      break
    case 'new-folder':
      createNewFolder()
      break
    case 'open':
      if (contextMenu.target) {
        handleIconOpen(contextMenu.target)
      }
      break
    case 'delete':
      if (contextMenu.target && contextMenu.target.type !== 'system') {
        deleteIcon(contextMenu.target.id)
      }
      break
    case 'refresh':
      loadUserState()
      break
    case 'personalize':
    case 'display':
      openSettingsPanel()
      break
  }
}

const createNewTxtFile = () => {
  const name = `新建文本文档 (${fileIdCounter++}).txt`
  const newFile = {
    id: `txt-${Date.now()}`,
    name: name,
    type: 'txt',
    icon: 'txt',
    x: contextMenu.position.x,
    y: contextMenu.position.y - 40,
    content: '',
    createdAt: new Date().toISOString()
  }
  desktopIcons.value.push(newFile)
  saveUserState()
}

const deleteIcon = (id) => {
  const index = desktopIcons.value.findIndex(i => i.id === id)
  if (index > -1) {
    desktopIcons.value.splice(index, 1)
    saveUserState()
  }
}

const openNotepad = () => {
  showStartMenu.value = false
  editingFile.value = null
  notepadVisible.value = true
}

const openNotepadWithFile = (file) => {
  editingFile.value = { ...file }
  notepadVisible.value = true
}

const handleNotepadClose = () => {
  notepadVisible.value = false
  editingFile.value = null
}

const openBrowser = () => {
  showStartMenu.value = false
  browserVisible.value = true
}

const handleBrowserClose = () => {
  browserVisible.value = false
}

const openTerminal = (path = null) => {
  showStartMenu.value = false
  terminalInitialPath.value = path
  terminalVisible.value = true
}

const handleOpenTerminalFromExplorer = (path) => {
  fileExplorerVisible.value = false
  openTerminal(path)
}

const handleTerminalClose = () => {
  terminalVisible.value = false
  terminalInitialPath.value = null
}

const openWeather = () => {
  showStartMenu.value = false
  weatherVisible.value = true
}

const handleWeatherClose = () => {
  weatherVisible.value = false
}

const handleNotepadSave = (fileData) => {
  if (fileData.id) {
    const existingIcon = desktopIcons.value.find(i => i.id === fileData.id)
    if (existingIcon) {
      existingIcon.name = fileData.name
      existingIcon.content = fileData.content
    }
  } else {
    const newFile = {
      id: `txt-${Date.now()}`,
      name: fileData.name || '未命名.txt',
      type: 'txt',
      icon: 'txt',
      x: 30,
      y: 30 + desktopIcons.value.filter(i => i.type === 'txt' || i.type === 'file').length * 100,
      content: fileData.content,
      createdAt: new Date().toISOString()
    }
    desktopIcons.value.push(newFile)
  }
  saveUserState()
  handleNotepadClose()
}

const toggleWindow = (win) => {
  console.log('Toggle window:', win)
}

const loadWallpaper = () => {
  try {
    const savedWallpaper = localStorage.getItem('wallpaper')
    if (savedWallpaper) {
      wallpaper.value = savedWallpaper
    }
  } catch (err) {
    console.error('加载壁纸失败:', err)
  }
}

const handleKeyDown = (e) => {
  if (e.key === 'Escape') {
    showStartMenu.value = false
    closeContextMenu()
  }
}

const saveUserState = () => {
  console.log('正在保存桌面状态，图标数量:', desktopIcons.value.length)
  
  try {
    localStorage.setItem('desktop', JSON.stringify(desktopIcons.value))
    console.log('本地存储保存成功')
  } catch (err) {
    console.error('本地存储保存失败:', err)
  }
}

const loadUserState = () => {
  try {
    const saved = localStorage.getItem('desktop')
    if (saved) {
      const parsed = JSON.parse(saved)
      if (Array.isArray(parsed) && parsed.length > 0) {
        desktopIcons.value = parsed
        console.log('从本地存储加载成功，图标数量:', parsed.length)
        return
      }
    }
    console.log('本地存储中没有保存的状态，使用默认图标')
    desktopIcons.value = [...defaultIcons]
  } catch (err) {
    console.error('加载状态失败，使用默认图标:', err)
    desktopIcons.value = [...defaultIcons]
  }
}

onMounted(() => {
  updateTime()
  timeInterval = setInterval(updateTime, 1000)
  document.addEventListener('keydown', handleKeyDown)
  loadUserState()
  loadWallpaper()
})

onUnmounted(() => {
  if (timeInterval) {
    clearInterval(timeInterval)
  }
  document.removeEventListener('keydown', handleKeyDown)
})

const getFileType = (fileName) => {
  const ext = fileName.split('.').pop().toLowerCase()
  const imageExts = ['jpg', 'jpeg', 'png', 'gif', 'bmp', 'webp', 'svg']
  const videoExts = ['mp4', 'avi', 'mov', 'wmv', 'mkv', 'webm', 'flv']
  
  if (imageExts.includes(ext)) return 'image'
  if (videoExts.includes(ext)) return 'video'
  if (ext === 'txt') return 'txt'
  return 'file'
}

const getFileIcon = (type) => {
  const iconMap = {
    image: 'image',
    video: 'video',
    txt: 'txt',
    file: 'file'
  }
  return iconMap[type] || 'file'
}

const handleDragEnter = (e) => {
  isDragOver.value = true
}

const handleDragOver = (e) => {
  isDragOver.value = true
}

const handleDragLeave = (e) => {
  if (!e.relatedTarget || !e.relatedTarget.closest('.windows-desktop')) {
    isDragOver.value = false
  }
}

const handleDrop = async (e) => {
  isDragOver.value = false
  
  const files = e.dataTransfer.files
  if (!files || files.length === 0) return
  
  for (const file of files) {
    await handleFileUpload(file, e.clientX, e.clientY)
  }
}

const handleFileUpload = async (file, x, y) => {
  const fallbackUpload = () => {
    const reader = new FileReader()
    reader.onload = (e) => {
      const fileType = getFileType(file.name)
      const newFileIcon = {
        id: `file-${Date.now()}-${Math.random().toString(36).substr(2, 9)}`,
        name: file.name,
        type: fileType,
        icon: getFileIcon(fileType),
        x: x,
        y: y,
        fileUrl: e.target.result,
        size: file.size,
        createdAt: new Date().toISOString()
      }
      desktopIcons.value.push(newFileIcon)
      saveUserState()
    }
    
    if (file.type.startsWith('image/') || file.type.startsWith('video/')) {
      reader.readAsDataURL(file)
    } else {
      reader.readAsText(file)
    }
  }
  
  try {
    const formData = new FormData()
    formData.append('file', file)
    
    const response = await api.uploadFile(formData)
    
    if (response.success) {
      const fileType = getFileType(file.name)
      const newFileIcon = {
        id: `file-${Date.now()}-${Math.random().toString(36).substr(2, 9)}`,
        name: file.name,
        type: fileType,
        icon: getFileIcon(fileType),
        x: x,
        y: y,
        fileUrl: response.fileUrl,
        size: file.size,
        createdAt: new Date().toISOString()
      }
      desktopIcons.value.push(newFileIcon)
      saveUserState()
    } else {
      console.log('后端上传失败，使用本地回退方案:', response.message)
      fallbackUpload()
    }
  } catch (err) {
    console.error('文件上传失败:', err)
    fallbackUpload()
  }
}

const createNewFolder = () => {
  const name = `新建文件夹 (${fileIdCounter++})`
  const newFolder = {
    id: `folder-${Date.now()}`,
    name: name,
    type: 'folder',
    icon: 'folder',
    x: contextMenu.position.x,
    y: contextMenu.position.y - 40,
    path: `C:\\Users\\${props.user?.username || 'User'}\\Desktop\\${name}`,
    createdAt: new Date().toISOString()
  }
  desktopIcons.value.push(newFolder)
  saveUserState()
}

const openImageViewer = (file) => {
  viewingImage.value = { ...file }
  imageViewerVisible.value = true
}

const handleImageViewerClose = () => {
  imageViewerVisible.value = false
  viewingImage.value = null
}

const openVideoPlayer = (file) => {
  viewingVideo.value = { ...file }
  videoPlayerVisible.value = true
}

const handleVideoPlayerClose = () => {
  videoPlayerVisible.value = false
  viewingVideo.value = null
}

const openSettingsPanel = () => {
  settingsVisible.value = true
}

const handleSettingsClose = () => {
  settingsVisible.value = false
}

const handleApplyWallpaper = (wallpaperUrl) => {
  wallpaper.value = wallpaperUrl
  try {
    localStorage.setItem('wallpaper', wallpaperUrl)
  } catch (err) {
    console.error('保存壁纸失败:', err)
  }
}

const openFileExplorer = (path) => {
  explorerPath.value = path
  fileExplorerVisible.value = true
}

const handleFileExplorerClose = () => {
  fileExplorerVisible.value = false
}

const handleExplorerOpenFile = (file) => {
  handleFileExplorerClose()
  handleIconOpen(file)
}
</script>

<style scoped>
.windows-desktop {
  width: 100%;
  height: 100%;
  position: relative;
  overflow: hidden;
}

.desktop-wallpaper {
  width: 100%;
  height: 100%;
  position: absolute;
  top: 0;
  left: 0;
  background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
}

.desktop-icons {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 48px;
  padding: 10px;
}

.taskbar {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 48px;
  background: rgba(23, 23, 23, 0.95);
  backdrop-filter: blur(20px);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 8px;
  z-index: 1000;
}

.taskbar-left {
  display: flex;
  align-items: center;
  gap: 4px;
}

.start-btn {
  width: 48px;
  height: 48px;
  background: transparent;
  border: none;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  transition: background 0.1s;
}

.start-btn:hover {
  background: rgba(255, 255, 255, 0.1);
}

.search-box {
  height: 36px;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.1);
  display: flex;
  align-items: center;
  padding: 0 12px;
  gap: 8px;
  min-width: 280px;
}

.search-icon {
  opacity: 0.7;
}

.search-text {
  color: rgba(255, 255, 255, 0.7);
  font-size: 14px;
}

.taskbar-middle {
  display: flex;
  align-items: center;
  gap: 2px;
  flex: 1;
  justify-content: center;
}

.taskbar-item {
  height: 44px;
  min-width: 48px;
  padding: 0 12px;
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  background: transparent;
  border: none;
  color: white;
  position: relative;
}

.taskbar-item:hover {
  background: rgba(255, 255, 255, 0.1);
}

.taskbar-item.active::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 24px;
  height: 3px;
  background: #60a5fa;
  border-radius: 3px 3px 0 0;
}

.taskbar-item-title {
  font-size: 12px;
}

.taskbar-right {
  display: flex;
  align-items: center;
  gap: 8px;
}

.system-tray {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 0 8px;
  height: 40px;
  color: white;
}

.taskbar-clock {
  text-align: right;
  color: white;
  padding: 0 8px;
  height: 48px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  cursor: pointer;
}

.taskbar-clock:hover {
  background: rgba(255, 255, 255, 0.1);
}

.clock-time {
  font-size: 12px;
  line-height: 1.2;
}

.clock-date {
  font-size: 11px;
  line-height: 1.2;
  opacity: 0.8;
}

.start-menu {
  position: absolute;
  bottom: 48px;
  left: 0;
  width: 600px;
  height: 500px;
  background: rgba(23, 23, 23, 0.98);
  backdrop-filter: blur(30px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  z-index: 1001;
  display: flex;
  flex-direction: column;
}

.start-menu-left {
  flex: 1;
  padding: 12px;
  overflow-y: auto;
  border-right: 1px solid rgba(255, 255, 255, 0.05);
}

.start-menu-right {
  width: 200px;
  padding: 12px;
}

.start-menu-section {
  margin-bottom: 20px;
}

.section-title {
  color: rgba(255, 255, 255, 0.6);
  font-size: 12px;
  margin-bottom: 8px;
  padding: 0 8px;
}

.start-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 8px;
  cursor: pointer;
  color: white;
}

.start-item:hover {
  background: rgba(255, 255, 255, 0.08);
}

.start-item-icon {
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.start-item-text {
  font-size: 13px;
}

.start-menu-footer {
  height: 60px;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 16px;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 12px;
  color: white;
}

.user-avatar-small {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  overflow: hidden;
}

.user-name {
  font-size: 13px;
}

.power-btn {
  width: 40px;
  height: 40px;
  background: transparent;
  border: none;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  border-radius: 4px;
}

.power-btn:hover {
  background: rgba(255, 255, 255, 0.1);
}

.start-menu-tiles {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.tile-group {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 4px;
}

.tile {
  aspect-ratio: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: transform 0.1s;
  color: white;
  font-size: 12px;
  gap: 4px;
}

.tile:hover {
  transform: scale(0.98);
}

.tile-blue {
  background: #0078d4;
}

.tile-yellow {
  background: #ffc83d;
}

.tile-green {
  background: #107c10;
}

.tile-pink {
  background: #e3008c;
}

.windows-desktop.drag-over {
  background: rgba(96, 165, 250, 0.1);
}

.drag-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 48px;
  background: rgba(96, 165, 250, 0.15);
  border: 3px dashed #60a5fa;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  z-index: 100;
  pointer-events: none;
}

.drag-icon {
  margin-bottom: 16px;
  animation: bounce 0.6s ease-in-out infinite;
}

.drag-text {
  font-size: 20px;
  color: #60a5fa;
  font-weight: 600;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
}

@keyframes bounce {
  0%, 100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-10px);
  }
}

.desktop-wallpaper {
  width: 100%;
  height: 100%;
  position: absolute;
  top: 0;
  left: 0;
  background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}
</style>
