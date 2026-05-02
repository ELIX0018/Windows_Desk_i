import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
  withCredentials: true,
  headers: {
    'Content-Type': 'application/json'
  }
})

const uploadApi = axios.create({
  baseURL: '/api',
  timeout: 60000,
  withCredentials: true,
  headers: {
    'Content-Type': 'multipart/form-data'
  }
})

api.interceptors.response.use(
  response => response,
  error => {
    console.error('API Error:', error)
    return Promise.reject(error)
  }
)

export const login = async (username, password) => {
  try {
    const response = await api.post('/auth/login', { username, password })
    return response.data
  } catch (error) {
    console.log('使用本地登录模式')
    const users = [
      { username: 'admin', password: '123456' },
      { username: 'user', password: 'user123' }
    ]
    const user = users.find(u => u.username === username && u.password === password)
    if (user) {
      return { success: true, user: { username: user.username } }
    }
    return { success: false, message: '用户名或密码错误' }
  }
}

export const saveDesktopState = async (data) => {
  console.log('saveDesktopState 被调用，用户:', data.username, '图标数量:', data.icons?.length)
  
  try {
    localStorage.setItem(`desktop_${data.username}`, JSON.stringify(data.icons))
    console.log('已保存到本地存储')
  } catch (localErr) {
    console.error('本地存储保存失败:', localErr)
  }
  
  try {
    const response = await api.post('/desktop/save', data)
    console.log('已保存到后端API')
    return response.data
  } catch (error) {
    console.log('后端API保存失败，但已保存到本地存储')
    return { success: true, fromLocalStorage: true }
  }
}

export const getDesktopState = async (username) => {
  console.log('getDesktopState 被调用，用户:', username)
  
  let localData = null
  try {
    const saved = localStorage.getItem(`desktop_${username}`)
    if (saved) {
      localData = JSON.parse(saved)
      console.log('从本地存储加载到数据，图标数量:', localData?.length)
    }
  } catch (localErr) {
    console.error('本地存储读取失败:', localErr)
  }
  
  try {
    const response = await api.get(`/desktop/state/${username}`)
    console.log('从后端API加载到数据:', response.data)
    
    if (response.data && response.data.icons && response.data.icons.length > 0) {
      try {
        localStorage.setItem(`desktop_${username}`, JSON.stringify(response.data.icons))
      } catch (e) {}
      return response.data
    }
  } catch (error) {
    console.log('后端API加载失败，使用本地存储数据')
  }
  
  if (localData && Array.isArray(localData) && localData.length > 0) {
    return { success: true, icons: localData, fromLocalStorage: true }
  }
  
  console.log('没有找到任何保存的数据')
  return { success: false, icons: [] }
}

export const saveFile = async (data) => {
  try {
    const response = await api.post('/files/save', data)
    return response.data
  } catch (error) {
    console.log('使用本地存储保存文件')
    const files = JSON.parse(localStorage.getItem('files') || '{}')
    files[data.id || `file_${Date.now()}`] = data
    localStorage.setItem('files', JSON.stringify(files))
    return { success: true }
  }
}

export const getFile = async (fileId) => {
  try {
    const response = await api.get(`/files/${fileId}`)
    return response.data
  } catch (error) {
    console.log('使用本地存储加载文件')
    const files = JSON.parse(localStorage.getItem('files') || '{}')
    if (files[fileId]) {
      return { success: true, file: files[fileId] }
    }
    return { success: false }
  }
}

export const uploadFile = async (formData) => {
  try {
    const response = await uploadApi.post('/files/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    return response.data
  } catch (error) {
    console.log('后端文件上传失败:', error)
    return { success: false, message: '上传失败' }
  }
}

export const saveWallpaper = async (data) => {
  try {
    const response = await api.post('/wallpaper/save', data)
    return response.data
  } catch (error) {
    console.log('保存壁纸到后端失败:', error)
    return { success: false, message: '保存失败' }
  }
}

export const getWallpaper = async (username) => {
  try {
    const response = await api.get(`/wallpaper/${username}`)
    return response.data
  } catch (error) {
    console.log('从后端加载壁纸失败:', error)
    return { success: false }
  }
}

export default {
  login,
  saveDesktopState,
  getDesktopState,
  saveFile,
  getFile,
  uploadFile,
  saveWallpaper,
  getWallpaper
}
