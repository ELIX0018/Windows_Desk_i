<template>
  <div 
    class="context-menu"
    :style="menuStyle"
    @click="handleMenuClick"
    ref="menuRef"
  >
    <div 
      v-for="(item, index) in menuItems" 
      :key="index"
      class="menu-item"
      :class="{ 
        'menu-divider': item.divider,
        'menu-disabled': item.disabled,
        'has-submenu': item.submenu || item.children
      }"
      @click="itemClick(item)"
      @mouseenter="handleItemHover(item, $event)"
      @mouseleave="handleItemLeave(item)"
    >
      <template v-if="!item.divider">
        <span class="menu-label">{{ item.label }}</span>
        <span v-if="item.submenu || item.children" class="submenu-arrow">▶</span>
      </template>
    </div>
    
    <div 
      v-if="activeSubmenu && activeSubmenu.items"
      class="context-menu submenu"
      :style="submenuStyle"
      ref="submenuRef"
    >
      <div 
        v-for="(item, index) in activeSubmenu.items" 
        :key="index"
        class="menu-item"
        :class="{ 
          'menu-divider': item.divider,
          'menu-disabled': item.disabled
        }"
        @click="itemClick(item)"
      >
        <template v-if="!item.divider">
          <span class="menu-label">{{ item.label }}</span>
        </template>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, watch, nextTick } from 'vue'

const props = defineProps({
  menuItems: {
    type: Array,
    required: true
  },
  position: {
    type: Object,
    required: true
  }
})

const emit = defineEmits(['close', 'action'])

const menuRef = ref(null)
const submenuRef = ref(null)
const activeSubmenu = ref(null)
const submenuPosition = ref({ x: 0, y: 0 })

const menuStyle = computed(() => ({
  left: props.position.x + 'px',
  top: props.position.y + 'px'
}))

const submenuStyle = computed(() => ({
  left: submenuPosition.value.x + 'px',
  top: submenuPosition.value.y + 'px'
}))

const handleMenuClick = (e) => {
  e.stopPropagation()
}

const itemClick = (item) => {
  if (item.divider || item.disabled || item.submenu) return
  emit('action', item.id)
}

const handleItemHover = (item, event) => {
  if (item.children && item.children.length > 0) {
    const rect = event.currentTarget.getBoundingClientRect()
    activeSubmenu.value = { items: item.children }
    submenuPosition.value = {
      x: rect.right,
      y: rect.top
    }
  } else {
    activeSubmenu.value = null
  }
}

const handleItemLeave = (item) => {
  // Leave handling is done via mouseleave on the menu
}

const handleClickOutside = (e) => {
  if (menuRef.value && !menuRef.value.contains(e.target)) {
    if (submenuRef.value && !submenuRef.value.contains(e.target)) {
      emit('close')
    }
  }
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
  document.addEventListener('contextmenu', handleClickOutside)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
  document.removeEventListener('contextmenu', handleClickOutside)
})
</script>

<style scoped>
.context-menu {
  position: fixed;
  min-width: 200px;
  background: rgba(245, 245, 245, 0.98);
  border: 1px solid rgba(0, 0, 0, 0.15);
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
  padding: 4px 0;
  font-size: 13px;
  color: #333;
  z-index: 9999;
  user-select: none;
}

.context-menu.submenu {
  margin-left: -1px;
}

.menu-item {
  padding: 6px 24px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.menu-item:hover:not(.menu-disabled):not(.menu-divider) {
  background: #e5e5e5;
}

.menu-item.menu-disabled {
  color: #999;
  cursor: default;
}

.menu-item.menu-divider {
  padding: 0;
  margin: 4px 0;
  height: 1px;
  background: #dcdcdc;
  cursor: default;
}

.menu-label {
  white-space: nowrap;
}

.submenu-arrow {
  font-size: 9px;
  color: #666;
  margin-left: 20px;
}

.menu-item.has-submenu:hover .submenu-arrow {
  color: #333;
}
</style>
