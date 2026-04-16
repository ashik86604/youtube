'use client'

import axios from 'axios'

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1'

// Create axios instance
export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Add token to requests
apiClient.interceptors.request.use((config) => {
  if (typeof window !== 'undefined') {
    const token = localStorage.getItem('access_token')
    if (token) {
      config.headers.Authorization = `Token ${token}`
    }
  }
  return config
})

// API Service Functions
export const authAPI = {
  signup: (data: { username: string; email: string; password: string }) =>
    apiClient.post('/auth/signup/', data),
  login: (data: { username: string; password: string }) =>
    apiClient.post('/auth/login/', data),
  logout: () => apiClient.post('/auth/logout/'),
  getProfile: () => apiClient.get('/auth/profiles/me/'),
  updateProfile: (data: any) => apiClient.put('/auth/profiles/update_profile/', data),
}

export const videoAPI = {
  getVideos: (params?: any) => apiClient.get('/videos/', { params }),
  getVideo: (id: string) => apiClient.get(`/videos/${id}/`),
  uploadVideo: (data: FormData) =>
    apiClient.post('/videos/upload/', data, {
      headers: { 'Content-Type': 'multipart/form-data' },
    }),
  viewVideo: (id: string) => apiClient.get(`/videos/${id}/view/`),
  likeVideo: (id: string, likeType: string) =>
    apiClient.post(`/videos/${id}/like/`, { like_type: likeType }),
  unlikeVideo: (id: string) => apiClient.post(`/videos/${id}/unlike/`),
  getTrending: () => apiClient.get('/videos/trending/'),
  search: (q: string) => apiClient.get('/videos/search/', { params: { q } }),
}

export const commentAPI = {
  getComments: (videoId: string) =>
    apiClient.get('/comments/comments/', { params: { video_id: videoId } }),
  createComment: (videoId: string, text: string, parentId?: string) =>
    apiClient.post('/comments/comments/', {
      video_id: videoId,
      text,
      parent_comment: parentId,
    }),
}

export const subscriptionAPI = {
  subscribe: (channelId: string) =>
    apiClient.post('/auth/subscriptions/subscribe/', { channel_id: channelId }),
  unsubscribe: (channelId: string) =>
    apiClient.post('/auth/subscriptions/unsubscribe/', { channel_id: channelId }),
}

export const shortsAPI = {
  getShorts: (params?: any) => apiClient.get('/videos/shorts/', { params }),
  viewShort: (id: string) => apiClient.get(`/videos/shorts/${id}/view/`),
}
