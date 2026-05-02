<template>
  <div class="video-player" ref="playerRef">
    <div class="window-titlebar" @mousedown="handleTitlebarMouseDown">
      <div class="titlebar-icon">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="#0078d7">
          <path d="M18 4l2 4h-3l-2-4h-2l2 4h-3l-2-4H8l2 4H7L5 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V4h-4z"/>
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
    
    <div class="window-content">
      <div class="video-container" @click="togglePlay">
        <video 
          ref="videoRef"
          :src="fileData?.fileUrl"
          @loadedmetadata="onMetadataLoaded"
          @timeupdate="onTimeUpdate"
          @ended="onVideoEnded"
          @click.stop
          playsinline
        ></video>
        
        <div v-if="isLoading" class="loading-overlay">
          <div class="loading-spinner"></div>
          <div class="loading-text">加载中...</div>
        </div>
        
        <div v-if="!isPlaying && !isLoading && videoLoaded" class="play-overlay" @click="togglePlay">
          <div class="play-icon">
            <svg width="64" height="64" viewBox="0 0 24 24" fill="white">
              <path d="M8 5v14l11-7z"/>
            </svg>
          </div>
        </div>
      </div>
    </div>
    
    <div class="window-controls">
      <div class="controls-left">
        <button class="control-play-btn" @click="togglePlay">
          <svg v-if="isPlaying" width="24" height="24" viewBox="0 0 24 24" fill="currentColor">
            <path d="M6 19h4V5H6v14zm8-14v14h4V5h-4z"/>
          </svg>
          <svg v-else width="24" height="24" viewBox="0 0 24 24" fill="currentColor">
            <path d="M8 5v14l11-7z"/>
          </svg>
        </button>
        
        <button class="control-btn-small" @click="skipBackward">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M11 18V6l-8.5 6 8.5 6zm.5-6l8.5 6V6l-8.5 6z"/>
          </svg>
        </button>
        
        <button class="control-btn-small" @click="skipForward">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M4 18l8.5-6L4 6v12zm9-12v12l8.5-6L13 6z"/>
          </svg>
        </button>
        
        <span class="time-display">{{ formatTime(currentTime) }} / {{ formatTime(duration) }}</span>
      </div>
      
      <div class="controls-middle">
        <div class="progress-container" @click="seekTo">
          <div class="progress-bar">
            <div class="progress-filled" :style="{ width: progressPercent + '%' }"></div>
            <div class="progress-thumb" :style="{ left: progressPercent + '%' }"></div>
          </div>
        </div>
      </div>
      
      <div class="controls-right">
        <button class="control-btn-small" @click="toggleMute">
          <svg v-if="!isMuted && volume > 0" width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M3 9v6h4l5 5V4L7 9H3zm13.5 3c0-1.77-1.02-3.29-2.5-4.03v8.05c1.48-.73 2.5-2.25 2.5-4.02zM14 3.23v2.06c2.89.86 5 3.54 5 6.71s-2.11 5.85-5 6.71v2.06c4.01-.91 7-4.49 7-8.77s-2.99-7.86-7-8.77z"/>
          </svg>
          <svg v-else width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M16.5 12c0-1.77-1.02-3.29-2.5-4.03v2.21l2.45 2.45c.03-.2.05-.41.05-.63zm2.5 0c0 .94-.2 1.82-.54 2.64l1.51 1.51C20.63 14.91 21 13.5 21 12c0-4.28-2.99-7.86-7-8.77v2.06c2.89.86 5 3.54 5 6.71zM4.27 3L3 4.27 7.73 9H3v6h4l5 5v-6.73l4.25 4.25c-.67.52-1.42.93-2.25 1.18v2.06c1.38-.31 2.63-.95 3.69-1.81L19.73 21 21 19.73l-9-9L4.27 3zM12 4L9.91 6.09 12 8.18V4z"/>
          </svg>
        </button>
        
        <div class="volume-slider-container">
          <input 
            type="range" 
            class="volume-slider" 
            min="0" 
            max="1" 
            step="0.01" 
            v-model="volume"
            @input="onVolumeChange"
          />
        </div>
        
        <button class="control-btn-small" @click="toggleFullscreen">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M7 14H5v5h5v-2H7v-3zm-2-4h2V7h3V5H5v5zm12 7h-3v2h5v-5h-2v3zM14 5v2h3v3h2V5h-5z"/>
          </svg>
        </button>
      </div>
    </div>
    
    <div class="window-statusbar">
      <div class="statusbar-item">{{ fileData?.name }}</div>
      <div class="statusbar-divider"></div>
      <div class="statusbar-item" v-if="fileData?.size">{{ formatFileSize(fileData.size) }}</div>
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

const emit = defineEmits(['close'])

const playerRef = ref(null)
const videoRef = ref(null)
const isMaximized = ref(false)
const isDragging = ref(false)
const dragStartX = ref(0)
const dragStartY = ref(0)
const windowStartX = ref(0)
const windowStartY = ref(0)

const isPlaying = ref(false)
const currentTime = ref(0)
const duration = ref(0)
const volume = ref(1)
const isMuted = ref(false)
const isLoading = ref(true)
const videoLoaded = ref(false)

const windowTitle = computed(() => {
  return `${props.fileData?.name || '视频'} - 媒体播放器`
})

const progressPercent = computed(() => {
  if (duration.value > 0) {
    return (currentTime.value / duration.value) * 100
  }
  return 0
})

const handleTitlebarMouseDown = (e) => {
  if (e.target.closest('.control-btn')) return
  if (isMaximized.value) return
  
  isDragging.value = true
  dragStartX.value = e.clientX
  dragStartY.value = e.clientY
  
  const rect = playerRef.value.getBoundingClientRect()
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

const togglePlay = () => {
  if (!videoRef.value) return
  
  if (isPlaying.value) {
    videoRef.value.pause()
    isPlaying.value = false
  } else {
    videoRef.value.play()
    isPlaying.value = true
  }
}

const skipBackward = () => {
  if (!videoRef.value) return
  videoRef.value.currentTime = Math.max(0, videoRef.value.currentTime - 10)
}

const skipForward = () => {
  if (!videoRef.value) return
  videoRef.value.currentTime = Math.min(duration.value, videoRef.value.currentTime + 10)
}

const seekTo = (e) => {
  if (!videoRef.value || !duration.value) return
  
  const rect = e.currentTarget.getBoundingClientRect()
  const percent = (e.clientX - rect.left) / rect.width
  videoRef.value.currentTime = percent * duration.value
}

const toggleMute = () => {
  if (!videoRef.value) return
  isMuted.value = !isMuted.value
  videoRef.value.muted = isMuted.value
}

const onVolumeChange = () => {
  if (!videoRef.value) return
  videoRef.value.volume = volume.value
  if (volume.value > 0) {
    isMuted.value = false
    videoRef.value.muted = false
  }
}

const toggleFullscreen = () => {
  if (!playerRef.value) return
  
  if (!document.fullscreenElement) {
    playerRef.value.requestFullscreen()
  } else {
    document.exitFullscreen()
  }
}

const onMetadataLoaded = () => {
  if (!videoRef.value) return
  duration.value = videoRef.value.duration
  isLoading.value = false
  videoLoaded.value = true
}

const onTimeUpdate = () => {
  if (!videoRef.value) return
  currentTime.value = videoRef.value.currentTime
}

const onVideoEnded = () => {
  isPlaying.value = false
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

const formatTime = (seconds) => {
  if (!seconds || isNaN(seconds)) return '0:00'
  
  const hrs = Math.floor(seconds / 3600)
  const mins = Math.floor((seconds % 3600) / 60)
  const secs = Math.floor(seconds % 60)
  
  if (hrs > 0) {
    return `${hrs}:${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`
  }
  return `${mins}:${secs.toString().padStart(2, '0')}`
}

const formatFileSize = (bytes) => {
  if (bytes === 0) return '0 B'
  const k = 1024
  const sizes = ['B', 'KB', 'MB', 'GB']
  const i = Math.floor(Math.log(bytes) / Math.log(k))
  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i]
}

watch(() => props.fileData, () => {
  isPlaying.value = false
  currentTime.value = 0
  duration.value = 0
  isLoading.value = true
  videoLoaded.value = false
  
  nextTick(() => {
    if (videoRef.value) {
      videoRef.value.load()
    }
  })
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
.video-player {
  position: fixed;
  display: flex;
  flex-direction: column;
  background: #1a1a1a;
  border: 1px solid #0078d7;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  z-index: 1000;
  width: 900px;
  height: 600px;
}

.video-player {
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

.window-content {
  flex: 1;
  display: flex;
  overflow: hidden;
  background: #000;
}

.video-container {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  background: #000;
  cursor: pointer;
}

.video-container video {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
}

.loading-overlay, .play-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background: rgba(0, 0, 0, 0.5);
}

.loading-spinner {
  width: 40px;
  height: 40px;
  border: 3px solid rgba(96, 165, 250, 0.3);
  border-top-color: #60a5fa;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.loading-text {
  margin-top: 16px;
  font-size: 14px;
  color: #fff;
}

.play-icon {
  width: 80px;
  height: 80px;
  background: rgba(0, 120, 215, 0.8);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
}

.play-icon:hover {
  background: rgba(0, 120, 215, 1);
  transform: scale(1.1);
}

.window-controls {
  height: 50px;
  background: #333;
  display: flex;
  align-items: center;
  padding: 0 12px;
  gap: 12px;
}

.controls-left {
  display: flex;
  align-items: center;
  gap: 8px;
  min-width: 180px;
}

.control-play-btn {
  width: 36px;
  height: 36px;
  border: none;
  background: transparent;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  border-radius: 50%;
  transition: background 0.1s;
}

.control-play-btn:hover {
  background: rgba(255, 255, 255, 0.1);
}

.control-btn-small {
  width: 28px;
  height: 28px;
  border: none;
  background: transparent;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #ccc;
  border-radius: 2px;
  transition: all 0.1s;
}

.control-btn-small:hover {
  background: rgba(255, 255, 255, 0.1);
  color: #fff;
}

.time-display {
  font-size: 12px;
  color: #ccc;
  margin-left: 8px;
}

.controls-middle {
  flex: 1;
  display: flex;
  align-items: center;
}

.progress-container {
  flex: 1;
  height: 20px;
  display: flex;
  align-items: center;
  cursor: pointer;
}

.progress-bar {
  flex: 1;
  height: 4px;
  background: #555;
  border-radius: 2px;
  position: relative;
}

.progress-filled {
  height: 100%;
  background: #0078d7;
  border-radius: 2px;
  position: absolute;
  top: 0;
  left: 0;
}

.progress-thumb {
  width: 12px;
  height: 12px;
  background: #0078d7;
  border-radius: 50%;
  position: absolute;
  top: 50%;
  transform: translate(-50%, -50%);
  opacity: 0;
  transition: opacity 0.1s;
}

.progress-container:hover .progress-thumb {
  opacity: 1;
}

.controls-right {
  display: flex;
  align-items: center;
  gap: 8px;
  min-width: 120px;
  justify-content: flex-end;
}

.volume-slider-container {
  width: 60px;
  display: flex;
  align-items: center;
}

.volume-slider {
  width: 100%;
  height: 4px;
  background: #555;
  border-radius: 2px;
  outline: none;
  -webkit-appearance: none;
  cursor: pointer;
}

.volume-slider::-webkit-slider-thumb {
  -webkit-appearance: none;
  width: 12px;
  height: 12px;
  background: #0078d7;
  border-radius: 50%;
  cursor: pointer;
}

.window-statusbar {
  height: 24px;
  background: #333;
  border-top: 1px solid #444;
  display: flex;
  align-items: center;
  padding: 0 8px;
  font-size: 12px;
  color: #999;
}

.statusbar-item {
  padding: 0 8px;
}

.statusbar-divider {
  width: 1px;
  height: 16px;
  background: #444;
  margin: 0 4px;
}
</style>
