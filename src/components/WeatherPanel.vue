<template>
  <div class="weather-window" ref="weatherRef">
    <div class="window-titlebar" @mousedown="handleTitlebarMouseDown">
      <div class="titlebar-icon">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="#f472b6">
          <path d="M6.76 4.84l-1.8-1.79-1.41 1.41 1.79 1.79 1.42-1.41zM4 10.5H1v2h3v-2zm9-9.95h-2V3.5h2V.55zm7.45 3.91l-1.41-1.41-1.79 1.79 1.41 1.41 1.79-1.79zm-3.21 13.7l1.79 1.8 1.41-1.41-1.8-1.79-1.4 1.4zM20 10.5v2h3v-2h-3zm-8-5c-3.31 0-6 2.69-6 6s2.69 6 6 6 6-2.69 6-6-2.69-6-6-6zm-1 16.95h2V19.5h-2v2.95zm-7.45-3.91l1.41 1.41 1.79-1.8-1.41-1.41-1.79 1.8z"/>
        </svg>
      </div>
      <div class="titlebar-title">天气 - {{ locationName }}</div>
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
    
    <div class="weather-content">
      <div v-if="isLoading" class="loading-container">
        <div class="spinner"></div>
        <div class="loading-text">正在获取天气信息...</div>
      </div>
      
      <div v-else-if="hasError" class="error-container">
        <div class="error-icon">
          <svg width="64" height="64" viewBox="0 0 24 24" fill="#f87171">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-2h2v2zm0-4h-2V7h2v6z"/>
          </svg>
        </div>
        <div class="error-title">无法获取天气信息</div>
        <div class="error-message">{{ errorMessage }}</div>
        <button class="retry-btn" @click="loadWeather">重试</button>
      </div>
      
      <div v-else class="weather-display">
        <div class="weather-header">
          <div class="location-info">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="#60a5fa">
              <path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z"/>
            </svg>
            <span class="location-name">{{ locationName }}</span>
          </div>
          <div class="update-time">{{ formatTime(currentTime) }}</div>
        </div>
        
        <div class="current-weather">
          <div class="weather-main">
            <div class="weather-icon-large">
              <component :is="getWeatherIcon(weatherData?.weatherCode)" />
            </div>
            <div class="temperature-info">
              <span class="temperature">{{ weatherData?.temperature }}°C</span>
              <span class="feels-like">体感 {{ weatherData?.feelsLike }}°C</span>
            </div>
          </div>
          <div class="weather-description">
            <span class="condition">{{ weatherData?.description }}</span>
          </div>
        </div>
        
        <div class="weather-details">
          <div class="detail-item">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="#60a5fa">
              <path d="M12 2c-5.33 4.55-8 8.48-8 11.8 0 4.98 3.8 8.2 8 8.2s8-3.22 8-8.2c0-3.32-2.67-7.25-8-11.8zm0 18c-3.35 0-6-2.57-6-6.2 0-2.34 1.95-5.44 6-9.14 4.05 3.7 6 6.79 6 9.14 0 3.63-2.65 6.2-6 6.2zM7.83 14c.37c.69-1.39 2.17-2.29 3.83-2.29 1.3 0 2.48.51 3.32 1.35.37.37.58.88.58 1.41 0 1.1-.9 2-2 2H9.5c-.55 0-1-.45-1-1 0-.27.11-.52.33-.71z"/>
            </svg>
            <div class="detail-text">
              <span class="detail-label">湿度</span>
              <span class="detail-value">{{ weatherData?.humidity }}%</span>
            </div>
          </div>
          
          <div class="detail-item">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="#4ade80">
              <path d="M14.5 17c0 1.65-1.35 3-3 3s-3-1.35-3-3 1.35-3 3-3 3 1.35 3 3zm-1.35 3-3 3zM3 3zm.5-13H12v10h3v10h2V4h-2z"/>
            </svg>
            <div class="detail-text">
              <span class="detail-label">风速</span>
              <span class="detail-value">{{ weatherData?.windSpeed }} km/h</span>
            </div>
          </div>
          
          <div class="detail-item">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="#fbbf24">
              <path d="M6.76 4.84l-1.8-1.79-1.41 1.41 1.79 1.79 1.42-1.41zM4 10.5H1v2h3v-2zm9-9.95h-2V3.5h2V.55zm7.45 3.91l-1.41-1.41-1.79 1.79 1.41 1.41 1.79-1.79zm-3.21 13.7l1.79 1.8 1.41-1.41-1.8-1.79-1.4 1.4zM20 10.5v2h3v-2h-3zm-8-5c-3.31 0-6 2.69-6 6s2.69 6 6 6 6-2.69 6-6-2.69-6-6-6zm-1 16.95h2V19.5h-2v2.95zm-7.45-3.91l1.41 1.41 1.79-1.8-1.41-1.41-1.79 1.8z"/>
            </svg>
            <div class="detail-text">
              <span class="detail-label">能见度</span>
              <span class="detail-value">{{ weatherData?.visibility }} km</span>
            </div>
          </div>
          
          <div class="detail-item">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="#f472b6">
              <path d="M12 3v10.55c-.59-.34-1.27-.55-2-.55-2.21 0-4 1.79-4 4s1.79 4 4 4 4-1.79 4-4V7h4V3h-6z"/>
            </svg>
            <div class="detail-text">
              <span class="detail-label">气压</span>
              <span class="detail-value">{{ weatherData?.pressure }} hPa</span>
            </div>
          </div>
        </div>
        
        <div class="forecast-section">
          <div class="forecast-title">未来预报</div>
          <div class="forecast-list">
            <div v-for="(forecast, index) in forecastData" :key="index" class="forecast-item">
              <span class="forecast-day">{{ forecast.day }}</span>
              <div class="forecast-icon">
                <component :is="getWeatherIcon(forecast.weatherCode)" />
              </div>
              <span class="forecast-temp">{{ forecast.high }}°/{{ forecast.low }}°</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, h } from 'vue'

const emit = defineEmits(['close'])

const weatherRef = ref(null)
const isMaximized = ref(false)
const isDragging = ref(false)
const dragStartX = ref(0)
const dragStartY = ref(0)
const windowStartX = ref(0)
const windowStartY = ref(0)

const isLoading = ref(true)
const hasError = ref(false)
const errorMessage = ref('')
const locationName = ref('正在定位中...')
const currentTime = ref(new Date())

const weatherData = ref(null)
const forecastData = ref([])

const mockWeatherData = {
  temperature: 22,
  feelsLike: 20,
  humidity: 65,
  windSpeed: 12,
  visibility: 10,
  pressure: 1013,
  description: '晴',
  weatherCode: 1000
}

const mockForecastData = [
  { day: '今天', high: 25, low: 18, weatherCode: 1000 },
  { day: '明天', high: 23, low: 17, weatherCode: 1003 },
  { day: '周三', high: 21, low: 15, weatherCode: 1063 },
  { day: '周四', high: 24, low: 16, weatherCode: 1000 },
  { day: '周五', high: 26, low: 19, weatherCode: 1003 }
]

const getWeatherIcon = (code) => {
  const iconMap = {
    1000: () => h('svg', { width: 80, height: 80, viewBox: '0 0 24 24', fill: '#fbbf24' }, [
      h('path', { d: 'M6.76 4.84l-1.8-1.79-1.41 1.41 1.79 1.79 1.42-1.41zM4 10.5H1v2h3v-2zm9-9.95h-2V3.5h2V.55zm7.45 3.91l-1.41-1.41-1.79 1.79 1.41 1.41 1.79-1.79zm-3.21 13.7l1.79 1.8 1.41-1.41-1.8-1.79-1.4 1.4zM20 10.5v2h3v-2h-3zm-8-5c-3.31 0-6 2.69-6 6s2.69 6 6 6 6-2.69 6-6-2.69-6-6-6zm-1 16.95h2V19.5h-2v2.95zm-7.45-3.91l1.41 1.41 1.79-1.8-1.41-1.41-1.79 1.8z' })
    ]),
    1003: () => h('svg', { width: 80, height: 80, viewBox: '0 0 24 24', fill: '#94a3b8' }, [
      h('path', { d: 'M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM4.04 14.63c-.04.14.08.29.08.44 0 .83-.67 1.5-1.5 1.5s-1.5-.67-1.5-1.5.67-1.5 1.5-1.5c.16 0 .3.04.44.08.89-1.57 2.39-2.58 4.18-2.58.5 0 1 .08 1.47.22.64-.88 1.67-1.42 2.85-1.42 1.95 0 3.5 1.4 3.91 3.25.22-.04.45-.07.68-.07 1.38 0 2.5 1.12 2.5 2.5s-1.12 2.5-2.5 2.5H6c-2.21 0-4-1.79-4-4 0-1.92 1.36-3.53 3.14-3.91z' })
    ]),
    1063: () => h('svg', { width: 80, height: 80, viewBox: '0 0 24 24', fill: '#60a5fa' }, [
      h('path', { d: 'M17.5 6c-1.74 0-3.29.81-4.32 2.08-.9-.24-1.84-.39-2.82-.39-3.53 0-6.43 2.61-6.92 6.1-.29-1.17-.98-2.05-1.94-2.05-1.1 0-2 .9-2 2s.9 2 2 2c1.35 0 2.45-1.4 2.8-3.25.41.41.9.73 1.44.97C7.47 17 8.68 17 9.93 17h7.07c1.66 0 3-1.34 3-3s-1.34-3-3-3zm0-1.66-1.34-3-3-3zm0-.83-.34-1.58-.88-2.12.61-.17 1.16-.29 1.75-.29 1.93 0 3.5 1.57 3.5 3.5s-1.57 3.5-3.5 3.5H10.3c.09-.95.15-1.92.15-2.92 0-1.03-.07-2.05-.2-3.05.94-.71 1.72-1.63 2.18-2.69.37.21.8.34 1.27.34 1.38 0 2.5-1.12 2.5-2.5s-1.12-2.5-2.5-2.5z' })
    ])
  }
  return iconMap[code] || iconMap[1000]
}

const formatTime = (date) => {
  return date.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
}

const loadWeather = async () => {
  isLoading.value = true
  hasError.value = false
  
  try {
    const response = await fetch('https://ipapi.co/json/')
    if (response.ok) {
      const data = await response.json()
      locationName.value = data.city || data.region || '未知位置'
    } else {
      locationName.value = '北京市'
    }
  } catch (err) {
    console.log('获取位置失败，使用默认位置')
    locationName.value = '北京市'
  }
  
  try {
    await new Promise(resolve => setTimeout(resolve, 800))
    
    weatherData.value = mockWeatherData
    forecastData.value = mockForecastData
    isLoading.value = false
  } catch (err) {
    hasError.value = true
    errorMessage.value = '无法获取天气数据，请稍后重试。'
    isLoading.value = false
  }
}

const handleTitlebarMouseDown = (e) => {
  if (e.target.closest('.control-btn')) return
  if (isMaximized.value) return
  
  isDragging.value = true
  dragStartX.value = e.clientX
  dragStartY.value = e.clientY
  
  const rect = weatherRef.value.getBoundingClientRect()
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

let timeInterval = null

onMounted(() => {
  windowStartX.value = (window.innerWidth - 500) / 2
  windowStartY.value = (window.innerHeight - 600) / 2 - 50
  loadWeather()
  
  timeInterval = setInterval(() => {
    currentTime.value = new Date()
  }, 60000)
})

onUnmounted(() => {
  document.removeEventListener('mousemove', handleMouseMove)
  document.removeEventListener('mouseup', handleMouseUp)
  if (timeInterval) {
    clearInterval(timeInterval)
  }
})
</script>

<style scoped>
.weather-window {
  position: fixed;
  display: flex;
  flex-direction: column;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: 1px solid rgba(255, 255, 255, 0.2);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  z-index: 1000;
  width: 500px;
  height: 600px;
  left: v-bind('windowStartX + "px"');
  top: v-bind('windowStartY + "px"');
  border-radius: 8px;
  overflow: hidden;
}

.weather-window {
  width: v-bind('isMaximized ? "100%" : "500px"');
  height: v-bind('isMaximized ? "calc(100% - 48px)" : "600px"');
  left: v-bind('isMaximized ? "0" : windowStartX + "px"');
  top: v-bind('isMaximized ? "0" : windowStartY + "px"');
}

.window-titlebar {
  height: 32px;
  background: rgba(0, 0, 0, 0.2);
  backdrop-filter: blur(10px);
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
  color: white;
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
  color: white;
  transition: background 0.1s;
}

.control-btn:hover {
  background: rgba(255, 255, 255, 0.1);
}

.control-btn.close:hover {
  background: #e81123;
}

.weather-content {
  flex: 1;
  overflow-y: auto;
}

.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100%;
  color: white;
}

.spinner {
  width: 40px;
  height: 40px;
  border: 3px solid rgba(255, 255, 255, 0.3);
  border-top: 3px solid white;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 16px;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.loading-text {
  font-size: 14px;
  opacity: 0.9;
}

.error-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100%;
  color: white;
  padding: 20px;
  text-align: center;
}

.error-icon {
  margin-bottom: 16px;
}

.error-title {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 8px;
}

.error-message {
  font-size: 14px;
  opacity: 0.8;
  margin-bottom: 20px;
}

.retry-btn {
  padding: 8px 24px;
  background: rgba(255, 255, 255, 0.2);
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 4px;
  color: white;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.2s;
}

.retry-btn:hover {
  background: rgba(255, 255, 255, 0.3);
}

.weather-display {
  padding: 20px;
  color: white;
}

.weather-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.location-info {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 16px;
  font-weight: 500;
}

.location-name {
  opacity: 0.95;
}

.update-time {
  font-size: 12px;
  opacity: 0.7;
}

.current-weather {
  text-align: center;
  margin-bottom: 30px;
}

.weather-main {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 20px;
  margin-bottom: 10px;
}

.weather-icon-large {
  width: 100px;
  height: 100px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.temperature-info {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
}

.temperature {
  font-size: 64px;
  font-weight: 200;
  line-height: 1;
}

.feels-like {
  font-size: 14px;
  opacity: 0.8;
  margin-top: 4px;
}

.weather-description {
  margin-top: 10px;
}

.condition {
  font-size: 20px;
  font-weight: 500;
}

.weather-details {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
  margin-bottom: 30px;
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 8px;
}

.detail-text {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.detail-label {
  font-size: 12px;
  opacity: 0.7;
}

.detail-value {
  font-size: 16px;
  font-weight: 500;
}

.forecast-section {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 8px;
  padding: 16px;
}

.forecast-title {
  font-size: 14px;
  font-weight: 500;
  margin-bottom: 12px;
  opacity: 0.9;
}

.forecast-list {
  display: flex;
  justify-content: space-between;
}

.forecast-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  padding: 8px;
  border-radius: 4px;
  transition: background 0.2s;
}

.forecast-item:hover {
  background: rgba(255, 255, 255, 0.1);
}

.forecast-day {
  font-size: 12px;
  opacity: 0.8;
}

.forecast-icon {
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.forecast-temp {
  font-size: 13px;
  font-weight: 500;
}
</style>
