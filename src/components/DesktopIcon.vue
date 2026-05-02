<template>
  <div 
    class="desktop-icon"
    :class="{ selected: isSelected, dragging: isDragging }"
    :style="{ left: icon.x + 'px', top: icon.y + 'px' }"
    @click="handleClick"
    @dblclick="handleDblClick"
    @contextmenu="handleContextMenu"
    @mousedown="handleMouseDown"
    ref="iconRef"
  >
    <div class="icon-image">
      <component :is="iconComponent" />
    </div>
    <div class="icon-name" :title="icon.name">
      {{ icon.name }}
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, h } from 'vue'

const props = defineProps({
  icon: {
    type: Object,
    required: true
  },
  selected: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits(['select', 'open', 'contextmenu', 'dragend'])

const iconRef = ref(null)
const isDragging = ref(false)
const dragStartX = ref(0)
const dragStartY = ref(0)
const iconStartX = ref(0)
const iconStartY = ref(0)

const isSelected = computed(() => props.selected)

const iconComponent = computed(() => {
  const iconMap = {
    pc: () => h('svg', { width: 48, height: 48, viewBox: '0 0 24 24', fill: '#60a5fa' }, [
      h('path', { d: 'M20 18c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2H4c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2H0v2h24v-2h-4zM4 6h16v10H4V6z' })
    ]),
    recycle: () => h('svg', { width: 48, height: 48, viewBox: '0 0 24 24', fill: '#9ca3af' }, [
      h('path', { d: 'M6 19c0 1.1.9 2 2 2h8c1.1 0 2-.9 2-2V7H6v12zM19 4h-3.5l-1-1h-5l-1 1H5v2h14V4z' })
    ]),
    folder: () => h('svg', { width: 48, height: 48, viewBox: '0 0 24 24', fill: '#fbbf24' }, [
      h('path', { d: 'M10 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V8c0-1.1-.9-2-2-2h-8l-2-2z' })
    ]),
    txt: () => h('svg', { width: 48, height: 48, viewBox: '0 0 24 24', fill: '#60a5fa' }, [
      h('path', { d: 'M14 2H6c-1.1 0-1.99.9-1.99 2L4 20c0 1.1.89 2 1.99 2H18c1.1 0 2-.9 2-2V8l-6-6zm2 16H8v-2h8v2zm0-4H8v-2h8v2zm-3-5V3.5L18.5 9H13z' })
    ]),
    file: () => h('svg', { width: 48, height: 48, viewBox: '0 0 24 24', fill: '#a78bfa' }, [
      h('path', { d: 'M14 2H6c-1.1 0-1.99.9-1.99 2L4 20c0 1.1.89 2 1.99 2H18c1.1 0 2-.9 2-2V8l-6-6zm4 18H6V4h7v5h5v11z' })
    ]),
    image: () => h('svg', { width: 48, height: 48, viewBox: '0 0 24 24', fill: '#34d399' }, [
      h('path', { d: 'M21 19V5c0-1.1-.9-2-2-2H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2zM8.5 13.5l2.5 3.01L14.5 12l4.5 6H5l3.5-4.5z' })
    ]),
    video: () => h('svg', { width: 48, height: 48, viewBox: '0 0 24 24', fill: '#f472b6' }, [
      h('path', { d: 'M18 4l2 4h-3l-2-4h-2l2 4h-3l-2-4H8l2 4H7L5 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V4h-4zm-5 8.5L8 15V9l5 2.5z' })
    ]),
    pdf: () => h('svg', { width: 48, height: 48, viewBox: '0 0 24 24', fill: '#ef4444' }, [
      h('path', { d: 'M20 2H8c-1.1 0-1.99.9-1.99 2L4 20c0 1.1.89 2 1.99 2H16c1.1 0 2-.9 2-2V8l6-6h-4zm-5 7V3.5L19.5 9H15z' }),
      h('path', { d: 'M6 12h8v1H6zM10 14H9v-1h-1v1H6v4h1v-1h2v1h1v-4zM14 14h-1v1h-1v-1h-1v-2h1v1h1v-1h1v2z' })
    ])
  }
  return iconMap[props.icon.icon] || iconMap.file
})

const handleClick = (e) => {
  e.stopPropagation()
  emit('select', props.icon)
}

const handleDblClick = (e) => {
  e.stopPropagation()
  emit('open', props.icon)
}

const handleContextMenu = (e) => {
  e.preventDefault()
  e.stopPropagation()
  emit('contextmenu', e, props.icon)
}

const handleMouseDown = (e) => {
  if (e.button !== 0) return
  
  isDragging.value = true
  dragStartX.value = e.clientX
  dragStartY.value = e.clientY
  iconStartX.value = props.icon.x
  iconStartY.value = props.icon.y
  
  emit('select', props.icon)
  
  document.addEventListener('mousemove', handleMouseMove)
  document.addEventListener('mouseup', handleMouseUp)
}

const handleMouseMove = (e) => {
  if (!isDragging.value) return
  
  const deltaX = e.clientX - dragStartX.value
  const deltaY = e.clientY - dragStartY.value
  
  let newX = iconStartX.value + deltaX
  let newY = iconStartY.value + deltaY
  
  newX = Math.max(0, Math.min(newX, window.innerWidth - 80))
  newY = Math.max(0, Math.min(newY, window.innerHeight - 100))
  
  if (iconRef.value) {
    iconRef.value.style.left = newX + 'px'
    iconRef.value.style.top = newY + 'px'
  }
}

const handleMouseUp = (e) => {
  if (!isDragging.value) return
  
  isDragging.value = false
  
  const deltaX = e.clientX - dragStartX.value
  const deltaY = e.clientY - dragStartY.value
  
  let newX = iconStartX.value + deltaX
  let newY = iconStartY.value + deltaY
  
  newX = Math.max(0, Math.min(newX, window.innerWidth - 80))
  newY = Math.max(0, Math.min(newY, window.innerHeight - 100))
  
  if (Math.abs(deltaX) > 5 || Math.abs(deltaY) > 5) {
    emit('dragend', props.icon, newX, newY)
  }
  
  document.removeEventListener('mousemove', handleMouseMove)
  document.removeEventListener('mouseup', handleMouseUp)
}

onMounted(() => {})

onUnmounted(() => {
  document.removeEventListener('mousemove', handleMouseMove)
  document.removeEventListener('mouseup', handleMouseUp)
})
</script>

<style scoped>
.desktop-icon {
  position: absolute;
  width: 80px;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 4px;
  border-radius: 2px;
  cursor: pointer;
  transition: background 0.1s;
}

.desktop-icon:hover {
  background: rgba(255, 255, 255, 0.1);
}

.desktop-icon.selected {
  background: rgba(255, 255, 255, 0.2);
  border: 1px solid rgba(255, 255, 255, 0.3);
}

.desktop-icon.dragging {
  opacity: 0.8;
  z-index: 100;
}

.icon-image {
  width: 48px;
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 4px;
  filter: drop-shadow(0 2px 4px rgba(0, 0, 0, 0.3));
}

.icon-name {
  font-size: 12px;
  color: white;
  text-align: center;
  text-shadow: 0 1px 3px rgba(0, 0, 0, 0.8);
  word-break: break-word;
  line-height: 1.3;
  max-height: 2.6em;
  overflow: hidden;
}

.desktop-icon.selected .icon-name {
  background: rgba(0, 120, 215, 0.8);
  padding: 0 4px;
  border-radius: 2px;
}
</style>
