<template>
  <div class="terminal-window" ref="terminalRef">
    <div class="window-titlebar" @mousedown="handleTitlebarMouseDown">
      <div class="titlebar-icon">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="#4ade80">
          <path d="M20 4H4c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 14H4V8h16v10zm-8-2h6v-2h-6v2zm-4-4l4 3-4 3v-6z"/>
        </svg>
      </div>
      <div class="titlebar-title">命令提示符</div>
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
    
    <div class="terminal-content" ref="contentRef" @click="focusInput">
      <div class="terminal-output" ref="outputRef">
        <div class="output-line welcome-line">
          <span class="text-cyan">Microsoft Windows [版本 10.0.19042.985]</span>
        </div>
        <div class="output-line welcome-line">
          <span class="text-cyan">(c) 2021 Microsoft Corporation。保留所有权利。</span>
        </div>
        <div class="output-line"></div>
        
        <div v-for="(line, index) in outputLines" :key="index" class="output-line">
          <span v-if="line.type === 'prompt'" class="prompt-prefix">{{ line.prefix }}</span>
          <span v-if="line.type === 'prompt'" class="prompt-command">{{ line.command }}</span>
          <span v-else-if="line.type === 'output'" :class="'text-' + (line.color || 'white')">{{ line.text }}</span>
          <span v-else-if="line.type === 'error'" class="text-red">{{ line.text }}</span>
          <span v-else-if="line.type === 'success'" class="text-green">{{ line.text }}</span>
        </div>
        
        <div class="output-line input-line">
          <span class="prompt-prefix">{{ currentPrompt }}</span>
          <input 
            ref="inputRef"
            type="text" 
            v-model="currentInput" 
            @keydown="handleKeyDown"
            class="terminal-input"
            autocomplete="off"
            spellcheck="false"
          />
          <span class="cursor" :class="{ blink: true }"></span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, nextTick, watch } from 'vue'

const props = defineProps({
  initialPath: {
    type: String,
    default: null
  }
})

const emit = defineEmits(['close'])

const terminalRef = ref(null)
const contentRef = ref(null)
const outputRef = ref(null)
const inputRef = ref(null)

const isMaximized = ref(false)
const isDragging = ref(false)
const dragStartX = ref(0)
const dragStartY = ref(0)
const windowStartX = ref(0)
const windowStartY = ref(0)

const currentInput = ref('')
const outputLines = ref([])
const commandHistory = ref([])
const historyIndex = ref(-1)

const currentPath = ref('C:\\')

const fileSystem = ref({
  'C:\\': {
    type: 'directory',
    children: {
      'Users': {
        type: 'directory',
        children: {
          'Guest': {
            type: 'directory',
            children: {
              'Desktop': {
                type: 'directory',
                children: {
                  'readme.txt': {
                    type: 'file',
                    content: '欢迎使用仿Windows桌面系统！\n\n这是一个基于Vue开发的在线Windows桌面模拟。\n\n可用命令：ls, cd, pwd, cat, mkdir, rm, clear, help, curl, echo, date, whoami'
                  },
                  'notes.txt': {
                    type: 'file',
                    content: '开发笔记：\n- 使用Vue 3 + Vite开发\n- 组件化设计\n- 支持文件拖拽上传'
                  }
                }
              },
              'Documents': {
                type: 'directory',
                children: {
                  'report.docx': {
                    type: 'file',
                    content: '这是一个文档文件'
                  }
                }
              },
              'Downloads': {
                type: 'directory',
                children: {}
              }
            }
          }
        }
      },
      'Windows': {
        type: 'directory',
        children: {
          'System32': {
            type: 'directory',
            children: {}
          }
        }
      },
      'Program Files': {
        type: 'directory',
        children: {}
      }
    }
  }
})

const currentPrompt = computed(() => {
  return currentPath.value + '>'
})

const scrollToBottom = () => {
  nextTick(() => {
    if (outputRef.value) {
      outputRef.value.scrollTop = outputRef.value.scrollHeight
    }
  })
}

const focusInput = () => {
  nextTick(() => {
    inputRef.value?.focus()
  })
}

const addOutputLine = (type, text, color = null) => {
  outputLines.value.push({
    type: type,
    text: text,
    color: color
  })
  scrollToBottom()
}

const addPromptLine = (command) => {
  outputLines.value.push({
    type: 'prompt',
    prefix: currentPrompt.value,
    command: command
  })
  scrollToBottom()
}

const getCurrentDir = () => {
  const parts = currentPath.value.split('\\').filter(p => p)
  let current = fileSystem.value['C:\\']
  
  for (let i = 1; i < parts.length; i++) {
    if (current && current.children && current.children[parts[i]]) {
      current = current.children[parts[i]]
    } else {
      return null
    }
  }
  return current
}

const resolvePath = (path) => {
  if (path.startsWith('C:\\') || path.startsWith('c:\\')) {
    return path
  }
  
  let parts = currentPath.value.split('\\').filter(p => p)
  
  if (path === '..') {
    if (parts.length > 1) {
      parts.pop()
    }
  } else if (path === '.') {
  } else {
    const newParts = path.split('\\').filter(p => p)
    for (const part of newParts) {
      if (part === '..') {
        if (parts.length > 1) {
          parts.pop()
        }
      } else if (part !== '.') {
        parts.push(part)
      }
    }
  }
  
  if (parts.length === 0) {
    return 'C:\\'
  }
  
  return parts.join('\\') + (parts[parts.length - 1] === 'C:' ? '\\' : '\\')
}

const executeCommand = async (commandLine) => {
  const trimmed = commandLine.trim()
  if (!trimmed) return
  
  addPromptLine(trimmed)
  commandHistory.value.push(trimmed)
  historyIndex.value = commandHistory.value.length
  
  const parts = trimmed.split(/\s+/)
  const command = parts[0].toLowerCase()
  const args = parts.slice(1)
  
  switch (command) {
    case 'help':
      cmdHelp()
      break
    case 'ls':
    case 'dir':
      cmdLs(args)
      break
    case 'cd':
      cmdCd(args)
      break
    case 'pwd':
      cmdPwd()
      break
    case 'cat':
    case 'type':
      cmdCat(args)
      break
    case 'mkdir':
    case 'md':
      cmdMkdir(args)
      break
    case 'rm':
    case 'del':
      cmdRm(args)
      break
    case 'clear':
    case 'cls':
      cmdClear()
      break
    case 'echo':
      cmdEcho(args)
      break
    case 'date':
      cmdDate()
      break
    case 'time':
      cmdTime()
      break
    case 'whoami':
      cmdWhoami()
      break
    case 'curl':
      await cmdCurl(args)
      break
    case 'exit':
      handleClose()
      break
    case '':
      break
    default:
      addOutputLine('error', `'${command}' 不是内部或外部命令，也不是可运行的程序或批处理文件。`)
  }
}

const cmdHelp = () => {
  addOutputLine('output', '可用命令：', 'cyan')
  addOutputLine('output', '')
  addOutputLine('output', '  help          - 显示此帮助信息', 'white')
  addOutputLine('output', '  ls / dir      - 列出当前目录内容', 'white')
  addOutputLine('output', '  cd <目录>     - 切换目录 (cd .. 返回上级)', 'white')
  addOutputLine('output', '  pwd           - 显示当前目录', 'white')
  addOutputLine('output', '  cat / type    - 显示文件内容', 'white')
  addOutputLine('output', '  mkdir / md    - 创建目录', 'white')
  addOutputLine('output', '  rm / del      - 删除文件/目录', 'white')
  addOutputLine('output', '  clear / cls   - 清屏', 'white')
  addOutputLine('output', '  echo <文本>   - 输出文本', 'white')
  addOutputLine('output', '  date          - 显示日期', 'white')
  addOutputLine('output', '  time          - 显示时间', 'white')
  addOutputLine('output', '  whoami        - 显示当前用户', 'white')
  addOutputLine('output', '  curl <URL>    - 获取URL内容', 'white')
  addOutputLine('output', '  exit          - 退出命令提示符', 'white')
  addOutputLine('output', '')
}

const cmdLs = (args) => {
  const currentDir = getCurrentDir()
  if (!currentDir || !currentDir.children) {
    addOutputLine('error', '无法访问目录')
    return
  }
  
  const showAll = args.includes('-a') || args.includes('/a')
  const showDetails = args.includes('-l') || args.includes('/l')
  
  const children = currentDir.children
  const keys = Object.keys(children)
  
  if (keys.length === 0) {
    addOutputLine('output', '  目录为空')
  } else {
    if (showDetails) {
      addOutputLine('output', '  类型          名称', 'cyan')
      addOutputLine('output', '  -------------------------')
      for (const key of keys) {
        const item = children[key]
        const type = item.type === 'directory' ? '<DIR>' : '     '
        addOutputLine('output', `  ${type}         ${key}`, item.type === 'directory' ? 'cyan' : 'white')
      }
    } else {
      const dirs = keys.filter(k => children[k].type === 'directory')
      const files = keys.filter(k => children[k].type === 'file')
      
      for (const dir of dirs) {
        addOutputLine('output', `  [${dir}]`, 'cyan')
      }
      for (const file of files) {
        addOutputLine('output', `  ${file}`, 'white')
      }
    }
  }
  addOutputLine('output', '')
}

const cmdCd = (args) => {
  if (args.length === 0) {
    addOutputLine('output', currentPath.value)
    return
  }
  
  const target = args[0]
  
  if (target === '\\' || target === '/') {
    currentPath.value = 'C:\\'
    return
  }
  
  const newPath = resolvePath(target)
  const parts = newPath.split('\\').filter(p => p)
  
  let testDir = fileSystem.value['C:\\']
  for (let i = 1; i < parts.length; i++) {
    if (testDir && testDir.children && testDir.children[parts[i]]) {
      testDir = testDir.children[parts[i]]
    } else {
      addOutputLine('error', `系统找不到指定的路径: ${target}`)
      return
    }
  }
  
  if (testDir && testDir.type === 'directory') {
    currentPath.value = newPath
  } else {
    addOutputLine('error', `目录名称无效: ${target}`)
  }
}

const cmdPwd = () => {
  addOutputLine('output', currentPath.value)
}

const cmdCat = (args) => {
  if (args.length === 0) {
    addOutputLine('error', '请指定文件名')
    return
  }
  
  const fileName = args[0]
  const currentDir = getCurrentDir()
  
  if (!currentDir || !currentDir.children || !currentDir.children[fileName]) {
    addOutputLine('error', `系统找不到指定的文件: ${fileName}`)
    return
  }
  
  const file = currentDir.children[fileName]
  if (file.type === 'directory') {
    addOutputLine('error', '访问被拒绝')
    return
  }
  
  const lines = file.content.split('\n')
  for (const line of lines) {
    addOutputLine('output', line)
  }
}

const cmdMkdir = (args) => {
  if (args.length === 0) {
    addOutputLine('error', '请指定目录名')
    return
  }
  
  const dirName = args[0]
  const currentDir = getCurrentDir()
  
  if (!currentDir || !currentDir.children) {
    addOutputLine('error', '无法创建目录')
    return
  }
  
  if (currentDir.children[dirName]) {
    addOutputLine('error', '子目录或文件已存在')
    return
  }
  
  currentDir.children[dirName] = {
    type: 'directory',
    children: {}
  }
  
  addOutputLine('success', `已创建目录: ${dirName}`)
}

const cmdRm = (args) => {
  if (args.length === 0) {
    addOutputLine('error', '请指定文件名')
    return
  }
  
  const name = args[0]
  const currentDir = getCurrentDir()
  
  if (!currentDir || !currentDir.children || !currentDir.children[name]) {
    addOutputLine('error', `系统找不到指定的文件: ${name}`)
    return
  }
  
  const item = currentDir.children[name]
  if (item.type === 'directory' && Object.keys(item.children).length > 0) {
    addOutputLine('error', '目录不是空的')
    return
  }
  
  delete currentDir.children[name]
  addOutputLine('success', `已删除: ${name}`)
}

const cmdClear = () => {
  outputLines.value = []
}

const cmdEcho = (args) => {
  addOutputLine('output', args.join(' '))
}

const cmdDate = () => {
  const now = new Date()
  addOutputLine('output', `当前日期: ${now.toLocaleDateString('zh-CN')}`)
}

const cmdTime = () => {
  const now = new Date()
  addOutputLine('output', `当前时间: ${now.toLocaleTimeString('zh-CN')}`)
}

const cmdWhoami = () => {
  addOutputLine('output', 'Guest')
}

const cmdCurl = async (args) => {
  if (args.length === 0) {
    addOutputLine('error', '请指定URL')
    return
  }
  
  let url = args[0]
  if (!url.startsWith('http://') && !url.startsWith('https://')) {
    url = 'https://' + url
  }
  
  addOutputLine('output', `  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current`)
  addOutputLine('output', `                                 Dload  Upload   Total   Spent    Left  Speed`)
  
  try {
    addOutputLine('output', '', 'white')
    addOutputLine('output', `正在连接: ${url}`, 'cyan')
    
    const response = await fetch(url, {
      method: 'GET',
      mode: 'cors'
    })
    
    if (response.ok) {
      const text = await response.text()
      const preview = text.substring(0, 500)
      addOutputLine('success', `HTTP ${response.status} OK`)
      addOutputLine('output', '')
      addOutputLine('output', '响应预览 (前500字符):', 'cyan')
      addOutputLine('output', '---')
      addOutputLine('output', preview.replace(/<[^>]*>/g, '').substring(0, 300))
      addOutputLine('output', '---')
    } else {
      addOutputLine('error', `HTTP ${response.status} ${response.statusText}`)
    }
  } catch (err) {
    addOutputLine('error', `连接失败: ${err.message}`)
    addOutputLine('output', '')
    addOutputLine('output', '提示: 由于浏览器CORS策略限制，部分网站可能无法直接访问。', 'yellow')
    addOutputLine('output', '建议使用浏览器组件访问外部网站。', 'yellow')
  }
}

const handleKeyDown = (e) => {
  switch (e.key) {
    case 'Enter':
      executeCommand(currentInput.value)
      currentInput.value = ''
      break
    case 'ArrowUp':
      e.preventDefault()
      if (historyIndex.value > 0) {
        historyIndex.value--
        currentInput.value = commandHistory.value[historyIndex.value]
      }
      break
    case 'ArrowDown':
      e.preventDefault()
      if (historyIndex.value < commandHistory.value.length - 1) {
        historyIndex.value++
        currentInput.value = commandHistory.value[historyIndex.value]
      } else {
        historyIndex.value = commandHistory.value.length
        currentInput.value = ''
      }
      break
    case 'Tab':
      e.preventDefault()
      const currentDir = getCurrentDir()
      if (currentDir && currentDir.children) {
        const input = currentInput.value
        const matches = Object.keys(currentDir.children).filter(name => 
          name.toLowerCase().startsWith(input.toLowerCase())
        )
        if (matches.length === 1) {
          currentInput.value = matches[0]
        }
      }
      break
    case 'Escape':
      currentInput.value = ''
      break
  }
}

const handleTitlebarMouseDown = (e) => {
  if (e.target.closest('.control-btn')) return
  if (isMaximized.value) return
  
  isDragging.value = true
  dragStartX.value = e.clientX
  dragStartY.value = e.clientY
  
  const rect = terminalRef.value.getBoundingClientRect()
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
  windowStartX.value = (window.innerWidth - 700) / 2
  windowStartY.value = (window.innerHeight - 500) / 2 - 50
  
  if (props.initialPath) {
    const normalizedPath = normalizeTerminalPath(props.initialPath)
    if (isValidPath(normalizedPath)) {
      currentPath.value = normalizedPath
      addOutputLine('output', `切换到目录: ${normalizedPath}`, 'cyan')
      addOutputLine('output', '')
    }
  }
  
  focusInput()
})

const normalizeTerminalPath = (path) => {
  let normalized = path.replace(/\//g, '\\')
  if (!normalized.endsWith('\\')) {
    normalized += '\\'
  }
  return normalized
}

const isValidPath = (path) => {
  const parts = path.split('\\').filter(p => p)
  let current = fileSystem.value['C:\\']
  
  for (let i = 1; i < parts.length; i++) {
    if (current && current.children && current.children[parts[i]]) {
      current = current.children[parts[i]]
    } else {
      return false
    }
  }
  
  return current && current.type === 'directory'
}

onUnmounted(() => {
  document.removeEventListener('mousemove', handleMouseMove)
  document.removeEventListener('mouseup', handleMouseUp)
})
</script>

<style scoped>
.terminal-window {
  position: fixed;
  display: flex;
  flex-direction: column;
  background: #0c0c0c;
  border: 1px solid #444;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
  font-family: 'Consolas', 'Courier New', monospace;
  z-index: 1000;
  width: 700px;
  height: 500px;
  left: v-bind('windowStartX + "px"');
  top: v-bind('windowStartY + "px"');
}

.terminal-window {
  width: v-bind('isMaximized ? "100%" : "700px"');
  height: v-bind('isMaximized ? "calc(100% - 48px)" : "500px"');
  left: v-bind('isMaximized ? "0" : windowStartX + "px"');
  top: v-bind('isMaximized ? "0" : windowStartY + "px"');
}

.window-titlebar {
  height: 32px;
  background: #202020;
  border-bottom: 1px solid #333;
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
  color: #ccc;
  font-size: 12px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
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
  color: #999;
  transition: background 0.1s;
}

.control-btn:hover {
  background: #333;
}

.control-btn.close:hover {
  background: #e81123;
  color: white;
}

.terminal-content {
  flex: 1;
  background: #0c0c0c;
  padding: 8px;
  overflow: hidden;
}

.terminal-output {
  height: 100%;
  overflow-y: auto;
  font-size: 14px;
  line-height: 1.5;
  color: #ccc;
}

.terminal-output::-webkit-scrollbar {
  width: 8px;
}

.terminal-output::-webkit-scrollbar-track {
  background: #1a1a1a;
}

.terminal-output::-webkit-scrollbar-thumb {
  background: #444;
  border-radius: 4px;
}

.output-line {
  min-height: 20px;
  white-space: pre-wrap;
  word-break: break-all;
}

.welcome-line {
  color: #00ccff;
}

.input-line {
  display: flex;
  align-items: center;
}

.prompt-prefix {
  color: #60a5fa;
  margin-right: 0;
}

.prompt-command {
  color: #fff;
}

.terminal-input {
  background: transparent;
  border: none;
  outline: none;
  color: #fff;
  font-family: 'Consolas', 'Courier New', monospace;
  font-size: 14px;
  padding: 0;
  margin: 0;
  width: 100%;
  caret-color: transparent;
}

.cursor {
  display: inline-block;
  width: 8px;
  height: 16px;
  background: #fff;
  margin-left: -8px;
  vertical-align: middle;
}

.cursor.blink {
  animation: blink 1s step-end infinite;
}

@keyframes blink {
  0%, 100% { opacity: 1; }
  50% { opacity: 0; }
}

.text-white { color: #ccc; }
.text-cyan { color: #00ccff; }
.text-green { color: #4ade80; }
.text-red { color: #f87171; }
.text-yellow { color: #fbbf24; }
.text-blue { color: #60a5fa; }
.text-pink { color: #f472b6; }
</style>
