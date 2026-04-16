'use client'

import { create } from 'zustand'

interface AuthState {
  user: any | null
  token: string | null
  isAuthenticated: boolean
  login: (user: any, token: string) => void
  logout: () => void
  setUser: (user: any) => void
}

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  token: null,
  isAuthenticated: false,
  
  login: (user, token) => {
    localStorage.setItem('access_token', token)
    set({ user, token, isAuthenticated: true })
  },
  
  logout: () => {
    localStorage.removeItem('access_token')
    set({ user: null, token: null, isAuthenticated: false })
  },
  
  setUser: (user) => set({ user }),
}))

interface VideoState {
  selectedVideo: any | null
  isPlaying: boolean
  currentTime: number
  duration: number
  setSelectedVideo: (video: any) => void
  setIsPlaying: (playing: boolean) => void
  setCurrentTime: (time: number) => void
  setDuration: (duration: number) => void
}

export const useVideoStore = create<VideoState>((set) => ({
  selectedVideo: null,
  isPlaying: false,
  currentTime: 0,
  duration: 0,
  setSelectedVideo: (video) => set({ selectedVideo: video }),
  setIsPlaying: (playing) => set({ isPlaying: playing }),
  setCurrentTime: (time) => set({ currentTime: time }),
  setDuration: (duration) => set({ duration }),
}))
