<template>
  <div class="settings-panel" ref="panelRef">
    <div class="window-titlebar" @mousedown="handleTitlebarMouseDown">
      <div class="titlebar-icon">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="#0078d7">
          <path d="M19.14 12.94c.04-.31.06-.63.06-.94 0-.31-.02-.63-.06-.94l2.03-1.58c.18-.14.23-.41.12-.61l-1.92-3.32c-.12-.22-.37-.29-.59-.22l-2.39.96c-.5-.38-1.03-.7-1.62-.94l-.36-2.54c-.04-.24-.24-.41-.48-.41h-3.84c-.24 0-.43.17-.47.41l-.36 2.54c-.59.24-1.13.57-1.62.94l-2.39-.96c-.22-.08-.47 0-.59.22L2.74 8.87c-.12.21-.08.47.12.61l2.03 1.58c-.04.31-.06.63-.06.94s.02.63.06.94l-2.03 1.58c-.18.14-.23.41-.12.61l1.92 3.32c.12.22.37.29.59.22l2.39-.96c.5.38 1.03.7 1.62.94l.36 2.54c.05.24.24.41.48.41h3.84c.24 0 .44-.17.47-.41l.36-2.54c.59-.24 1.13-.56 1.62-.94l2.39.96c.22.08.47 0 .59-.22l1.92-3.32c.12-.22.07-.47-.12-.61l-2.01-1.58zM12 15.6c-1.98 0-3.6-1.62-3.6-3.6s1.62-3.6 3.6-3.6 3.6 1.62 3.6 3.6-1.62 3.6-3.6 3.6z"/>
        </svg>
      </div>
      <div class="titlebar-title">设置 - 个性化</div>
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
    
    <div class="settings-content">
      <div class="settings-sidebar">
        <div class="sidebar-item active">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
            <path d="M21 19V5c0-1.1-.9-2-2-2H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2zM8.5 13.5l2.5 3.01L14.5 12l4.5 6H5l3.5-4.5z"/>
          </svg>
          <span>背景</span>
        </div>
        <div class="sidebar-item">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
            <path d="M19.14 12.94c.04-.31.06-.63.06-.94 0-.31-.02-.63-.06-.94l2.03-1.58c.18-.14.23-.41.12-.61l-1.92-3.32c-.12-.22-.37-.29-.59-.22l-2.39.96c-.5-.38-1.03-.7-1.62-.94l-.36-2.54c-.04-.24-.24-.41-.48-.41h-3.84c-.24 0-.43.17-.47.41l-.36 2.54c-.59.24-1.13.57-1.62.94l-2.39-.96c-.22-.08-.47 0-.59.22L2.74 8.87c-.12.21-.08.47.12.61l2.03 1.58c-.04.31-.06.63-.06.94s.02.63.06.94l-2.03 1.58c-.18.14-.23.41-.12.61l1.92 3.32c.12.22.37.29.59.22l2.39-.96c.5.38 1.03.7 1.62.94l.36 2.54c.05.24.24.41.48.41h3.84c.24 0 .44-.17.47-.41l.36-2.54c.59-.24 1.13-.56 1.62-.94l2.39.96c.22.08.47 0 .59-.22l1.92-3.32c.12-.22.07-.47-.12-.61l-2.01-1.58z"/>
          </svg>
          <span>颜色</span>
        </div>
        <div class="sidebar-item">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/>
          </svg>
          <span>主题</span>
        </div>
      </div>
      
      <div class="settings-main">
        <div class="settings-header">
          <h2>背景</h2>
          <p class="settings-subtitle">选择你的桌面背景</p>
        </div>
        
        <div class="settings-section">
          <div class="section-label">背景</div>
          <div class="dropdown-container">
            <select class="background-select" v-model="backgroundType">
              <option value="picture">图片</option>
              <option value="solid">纯色</option>
              <option value="slideshow">幻灯片放映</option>
            </select>
          </div>
        </div>
        
        <div class="settings-section" v-if="backgroundType === 'picture'">
          <div class="section-label">选择图片</div>
          
          <div class="wallpaper-preview">
            <div class="preview-wrapper">
              <div class="preview-screen">
                <div class="preview-desktop" :style="{ backgroundImage: selectedWallpaper ? `url(${selectedWallpaper})` : undefined }"></div>
                <div class="preview-taskbar"></div>
              </div>
            </div>
          </div>
          
          <div class="wallpaper-grid">
            <div 
              v-for="(wallpaper, index) in builtInWallpapers" 
              :key="index"
              class="wallpaper-item"
              :class="{ selected: selectedWallpaperIndex === index }"
              @click="selectWallpaper(wallpaper, index)"
            >
              <div class="wallpaper-thumb" :style="{ backgroundImage: `url(${wallpaper})` }"></div>
            </div>
            
            <div class="wallpaper-item upload-item" @click="triggerUpload">
              <div class="upload-area">
                <svg width="32" height="32" viewBox="0 0 24 24" fill="#666">
                  <path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM14 13v4h-4v-4H7l5-5 5 5h-3z"/>
                </svg>
                <span class="upload-text">浏览</span>
              </div>
              <input type="file" ref="fileInput" accept="image/*" @change="handleFileSelect" style="display: none;" />
            </div>
          </div>
          
          <div class="settings-section" v-if="selectedWallpaper">
            <div class="section-label">选择契合度</div>
            <div class="dropdown-container">
              <select class="fit-select" v-model="fitMode">
                <option value="fill">填充</option>
                <option value="fit">适应</option>
                <option value="stretch">拉伸</option>
                <option value="tile">平铺</option>
                <option value="center">居中</option>
                <option value="span">跨区</option>
              </select>
            </div>
          </div>
        </div>
        
        <div class="settings-section" v-if="backgroundType === 'solid'">
          <div class="section-label">选择背景色</div>
          <div class="color-grid">
            <div 
              v-for="(color, index) in solidColors" 
              :key="index"
              class="color-item"
              :class="{ selected: selectedColorIndex === index }"
              :style="{ backgroundColor: color }"
              @click="selectColor(index)"
            ></div>
          </div>
        </div>
        
        <div class="settings-actions">
          <button class="apply-btn" @click="applySettings">应用</button>
          <button class="cancel-btn" @click="handleClose">取消</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'

const props = defineProps({
  currentWallpaper: {
    type: String,
    default: null
  }
})

const emit = defineEmits(['close', 'applyWallpaper'])

const panelRef = ref(null)
const fileInput = ref(null)
const isMaximized = ref(false)
const isDragging = ref(false)
const dragStartX = ref(0)
const dragStartY = ref(0)
const windowStartX = ref(0)
const windowStartY = ref(0)

const backgroundType = ref('picture')
const selectedWallpaper = ref(props.currentWallpaper)
const selectedWallpaperIndex = ref(-1)
const fitMode = ref('fill')
const selectedColorIndex = ref(0)

const builtInWallpapers = ref([
  'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=beautiful%20mountain%20landscape%20with%20snow%20peaks%20at%20sunset&image_size=landscape_16_9',
  'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=peaceful%20lake%20reflection%20with%20autumn%20trees&image_size=landscape_16_9',
  'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=modern%20city%20skyline%20at%20night%20with%20neon%20lights&image_size=landscape_16_9',
  'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=tropical%20beach%20paradise%20with%20palm%20trees&image_size=landscape_16_9',
  'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=serene%20forest%20path%20with%20sunlight%20filtering&image_size=landscape_16_9',
  'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=abstract%20geometric%20pattern%20blue%20purple%20gradient&image_size=landscape_16_9'
])

const solidColors = ref([
  '#0078d4',
  '#00bcf2',
  '#00b294',
  '#00a300',
  '#bad80a',
  '#ffb900',
  '#e81123',
  '#ec008c',
  '#68217a',
  '#5c2d91',
  '#00188f',
  '#744da9',
  '#515c6b',
  '#7c7c7c',
  '#000000',
  '#ffffff'
])

const handleTitlebarMouseDown = (e) => {
  if (e.target.closest('.control-btn')) return
  if (isMaximized.value) return
  
  isDragging.value = true
  dragStartX.value = e.clientX
  dragStartY.value = e.clientY
  
  const rect = panelRef.value.getBoundingClientRect()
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

const selectWallpaper = (wallpaper, index) => {
  selectedWallpaper.value = wallpaper
  selectedWallpaperIndex.value = index
}

const triggerUpload = () => {
  fileInput.value?.click()
}

const handleFileSelect = (e) => {
  const file = e.target.files?.[0]
  if (!file) return
  
  const reader = new FileReader()
  reader.onload = (event) => {
    selectedWallpaper.value = event.target.result
    selectedWallpaperIndex.value = -1
  }
  reader.readAsDataURL(file)
}

const selectColor = (index) => {
  selectedColorIndex.value = index
  selectedWallpaper.value = null
}

const applySettings = () => {
  if (backgroundType.value === 'picture' && selectedWallpaper.value) {
    emit('applyWallpaper', selectedWallpaper.value)
  } else if (backgroundType.value === 'solid') {
    emit('applyWallpaper', solidColors.value[selectedColorIndex.value])
  }
  emit('close')
}

onMounted(() => {
  windowStartX.value = (window.innerWidth - 800) / 2
  windowStartY.value = (window.innerHeight - 600) / 2 - 50
})

onUnmounted(() => {
  document.removeEventListener('mousemove', handleMouseMove)
  document.removeEventListener('mouseup', handleMouseUp)
})
</script>

<style scoped>
.settings-panel {
  position: fixed;
  display: flex;
  flex-direction: column;
  background: #f0f0f0;
  border: 1px solid #0078d7;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  z-index: 1000;
  width: 800px;
  height: 600px;
}

.settings-panel {
  left: v-bind('windowStartX + "px"');
  top: v-bind('windowStartY + "px"');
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

.settings-content {
  flex: 1;
  display: flex;
  overflow: hidden;
}

.settings-sidebar {
  width: 200px;
  background: #f5f5f5;
  border-right: 1px solid #e0e0e0;
  padding: 12px 0;
}

.sidebar-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 20px;
  cursor: pointer;
  color: #666;
  transition: all 0.1s;
}

.sidebar-item:hover {
  background: #e5e5e5;
}

.sidebar-item.active {
  background: #e5e5e5;
  color: #0078d7;
}

.settings-main {
  flex: 1;
  padding: 24px 32px;
  overflow-y: auto;
  background: #fff;
}

.settings-header h2 {
  margin: 0 0 4px 0;
  font-size: 20px;
  font-weight: 600;
  color: #333;
}

.settings-subtitle {
  margin: 0 0 24px 0;
  font-size: 14px;
  color: #666;
}

.settings-section {
  margin-bottom: 24px;
}

.section-label {
  font-size: 14px;
  font-weight: 600;
  color: #333;
  margin-bottom: 12px;
}

.dropdown-container {
  max-width: 300px;
}

.background-select, .fit-select {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid #ccc;
  border-radius: 4px;
  background: #fff;
  font-size: 14px;
  color: #333;
  cursor: pointer;
}

.background-select:focus, .fit-select:focus {
  outline: none;
  border-color: #0078d7;
}

.wallpaper-preview {
  margin-bottom: 20px;
}

.preview-wrapper {
  display: flex;
  justify-content: center;
  padding: 20px;
  background: #f5f5f5;
  border-radius: 4px;
}

.preview-screen {
  width: 300px;
  height: 180px;
  background: #333;
  border-radius: 4px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.preview-desktop {
  flex: 1;
  background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
  background-size: cover;
  background-position: center;
}

.preview-taskbar {
  height: 20px;
  background: rgba(23, 23, 23, 0.95);
}

.wallpaper-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 12px;
}

.wallpaper-item {
  aspect-ratio: 16/9;
  border-radius: 4px;
  overflow: hidden;
  cursor: pointer;
  border: 2px solid transparent;
  transition: all 0.1s;
}

.wallpaper-item:hover {
  border-color: #999;
}

.wallpaper-item.selected {
  border-color: #0078d7;
}

.wallpaper-thumb {
  width: 100%;
  height: 100%;
  background-size: cover;
  background-position: center;
}

.upload-item {
  background: #f0f0f0;
  border: 2px dashed #ccc;
  display: flex;
  align-items: center;
  justify-content: center;
}

.upload-item:hover {
  border-color: #0078d7;
  background: #e8f4fd;
}

.upload-area {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
}

.upload-text {
  font-size: 12px;
  color: #666;
}

.color-grid {
  display: grid;
  grid-template-columns: repeat(8, 1fr);
  gap: 8px;
  max-width: 400px;
}

.color-item {
  aspect-ratio: 1;
  border-radius: 4px;
  cursor: pointer;
  border: 2px solid transparent;
  transition: all 0.1s;
}

.color-item:hover {
  border-color: #999;
}

.color-item.selected {
  border-color: #0078d7;
  box-shadow: 0 0 0 2px #fff, 0 0 0 4px #0078d7;
}

.settings-actions {
  display: flex;
  gap: 12px;
  margin-top: 32px;
  padding-top: 24px;
  border-top: 1px solid #e0e0e0;
}

.apply-btn {
  padding: 8px 24px;
  background: #0078d7;
  border: none;
  border-radius: 4px;
  color: white;
  font-size: 14px;
  cursor: pointer;
  transition: background 0.1s;
}

.apply-btn:hover {
  background: #106ebe;
}

.cancel-btn {
  padding: 8px 24px;
  background: transparent;
  border: 1px solid #ccc;
  border-radius: 4px;
  color: #333;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.1s;
}

.cancel-btn:hover {
  background: #f5f5f5;
}
</style>
